# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：
Releasing state lock. This may take a few moments...

Apply complete! Resources: 36 added, 0 changed, 0 destroyed.

- STEP 4 の `cloudfront_distribution_id`："E1AY55U9IK79ZM"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
(aie2026-exercises) @yama-k-0129 ➜ /workspaces/lecture-ai-engineering-2026/simplechat/terraform (lec07) $ aws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 10m \
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
2026-12-06T06:06:16.914000+00:00 2026/12/06/[$LATEST]d62b9860df3440f683e94ab9fe8e2406 Using model: us.amazon.nova-lite-v1:0
2026-12-06T06:06:17.671000+00:00 2026/12/06/[$LATEST]d62b9860df3440f683e94ab9fe8e2406 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなお手伝いが必要ですか？質問があれば、何でも聞いてくださいね。😊"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 25, "totalTokens": 27, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T06:06:17.674000+00:00 2026/12/06/[$LATEST]d62b9860df3440f683e94ab9fe8e2406 REPORT RequestId: 02ce5796-f136-450c-b75a-a53ce687d66b        Duration: 2534.65 ms    Billed Duration: 2910 ms   Memory Size: 128 MB      Max Memory Used: 90 MB  Init Duration: 374.36 ms
```

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装
- やったこと：基礎では、演習のログ・公開範囲・AWSリソース構成を確認し、推論料金を試算した。実装ではLambdaの出力上限を一時変更し、同じ入力で結果を比較してから元に戻した。
- 基礎の記録：
  - 動作：演習時のログでは `us.amazon.nova-lite-v1:0` を使用。入力2、出力25、合計27 tokens、LambdaのDurationは2534.65 ms、Billed Durationは2910 ms、最大メモリ使用量は90/128 MBだった。
  - 公開範囲：画面はCloudFrontで配信される。ログインできるのはCognitoに登録されたメールアドレスのみで、サインアップはできない。認証なしでAPIを呼ぶとHTTP/2 401が返ることを確認した。
  - 構成：CloudFrontとS3で画面を配信し、Cognitoで認証する。API GatewayからLambdaを呼び出し、LambdaがAmazon BedrockのNova Liteで回答を生成する。ログはCloudWatch Logs、Terraform stateはS3に保存する。stateのリソース一覧も確認した。
  - 月額試算：月20,000回（利用者100人×1日10回×20日）、演習ログの1回分（入力2、出力25 tokens）を仮定した。AWSのus-east-1価格表（入力 $0.00006/1K tokens、出力 $0.00024/1K tokens）で、推論料金は約$0.1224/月。別の同一入力テストでは入力23・出力59 tokensだったため、この値を毎回使うと約$0.3108/月。出力上限512 tokensを毎回使う場合は、入力2 tokensを前提に約$2.46/月が上限の目安となる。いずれもLambda等の料金と無料利用枠を含まず、会話履歴が増えると入力料金も増える。
  - 価格の参照先：[Amazon Bedrock料金ページ](https://aws.amazon.com/bedrock/pricing/)、[AWS公式価格表（us-east-1）](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrock/current/us-east-1/index.json)
- AIツールを使った箇所と、自分で確かめた範囲：Copilot SDKを用いたAIアシスタントがコード変更、Terraform plan/apply、Lambdaの呼び出しとログ確認、価格表の取得・試算を行った。本人は変更内容と結果の要約を確認し、AWSへの反映と元に戻す操作を事前に了承した。
- 気づき・疑問：作業中、最初はAWS_PROFILEを指定せずTerraform stateの取得に失敗したため、演習のSSOプロファイルを明示して再実行した。実装では変更をmaxTokensだけに絞り、同じ入力・plan・ログを比較して影響を切り分けた。16 tokensではstopReasonがmax_tokensになり、回答が途切れた。短いログを月額に単純換算すると会話履歴の増加を見落とすため、実測値と出力上限の両方で試算した。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：[`simplechat/lambda/index.py`](../../simplechat/lambda/index.py) の `inferenceConfig.maxTokens` を512から16に変更した。演習時のログで出力25 tokens、同じ検証入力を上限512で送ったときは出力59 tokensだったため、16では上限に達して回答が途中で止まり、費用上限と回答品質のトレードオフがログに現れると予想した。40〜64 tokensなら今回の入力では完了する可能性があるが、質問や会話履歴によって必要量は変わる。
- plan の差分（最後の行と、変わるリソース）：`aws_lambda_function.chat` のin-place更新のみ。差分は主に `source_code_hash`、最後の行は `Plan: 0 to add, 1 to change, 0 to destroy.`。削除・置き換えはなかった。
- 変更の前後の結果（同じ質問での違い）：Lambdaを直接呼び出して同じ日本語入力を送った（画面経由の比較ではない）。上限16では回答が「以下」で途切れ、`stopReason` は `max_tokens`、入力23・出力16 tokens、Durationは378.89 msだった。上限512では回答が完結し、`stopReason` は `end_turn`、入力23・出力59 tokens、Durationは2804.05 msだった。実行時間は初期化などにも左右されるため、単純な速度比較とはしない。
- 戻し方と、戻した結果：`maxTokens` を512に戻して保存済みplanを適用した。復旧後のplanは `No changes.`。Python構文確認も成功し、コードは変更前の状態に戻した。

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：2026年12月6日実施ずみ
