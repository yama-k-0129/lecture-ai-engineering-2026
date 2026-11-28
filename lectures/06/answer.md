# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：
[tools] MCP サーバー（app/mcp_servers.json）
AIエンジニアリング講座（AIE2026）における「3レベル」とは、宿題の難易度や取り組み方の構成を指しています。

この講座の宿題は、以下の3つのレベルに分かれています。

1. **基礎**：講義内容の確認を行うレベル
2. **実装**：実際に自分でコードを書くレベル
3. **発展**：さらに調査や発展的な内容を試してみるレベル

**3つのレベルのうち、どれか1つに取り組めばその回の宿題は完了**となります。原則として採点は行われませんので、ご自身の理解度や目的に合わせて選んで取り組んでみてください。

関連する回：第1回

--- trace ---
[tool call]   glossary_search_glossary({'query': '3レベル'})
[tool return] glossary_search_glossary -> [{"term": "宿題の3レベル", "lecture": 1, "definition": "AIE2026の宿題の構成。「基礎（講義内容の確認）」「実装（自分でコードを書く）」「発展（調査や試行）」の3段階があり、どれか1つに取り組…
[usage] 入力 717 tokens / 出力 173 tokens / モデル応答 2 回
- STEP 3 の [tool call]：
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
HTTP Request: GET https://modelcontextprotocol.io/robots.txt "HTTP/1.1 200 OK"
HTTP Request: GET https://modelcontextprotocol.io/ "HTTP/1.1 307 Temporary Redirect"
HTTP Request: GET https://modelcontextprotocol.io/robots.txt "HTTP/1.1 200 OK"
HTTP Request: GET https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro.md "HTTP/1.1 200 OK"
Model Context Protocol（MCP）は、AIアプリケーションと外部のデータソースやツールを接続するためのオープンソースの標準規格です。
AIにとっての「USB-Cポート」のような役割を果たし、ファイル、データベース、検索エンジンなどの外部システムとの連携を容易にします。
開発者は一度MCPに対応したサーバーやクライアントを構築すれば、多様なAIアプリケーションやエコシステムへ簡単に統合できるようになります。

（関連回：第15回）

--- trace ---
[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
[tool return] fetch_fetch -> Contents of https://modelcontextprotocol.io/:
> ## Documentation Index
> Fetch the complete documentation index at: http…
[usage] 入力 2,232 tokens / 出力 118 tokens / モデル応答 2 回
- STEP 4 の [tool call]：
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
[server] aws: URL に接続（https://knowledge-mcp.global.api.aws）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
Amazon S3 のバージョニングとは、1つのバケット内で同じオブジェクトの複数のバリエーション（すべてのバージョン）を保持し、誤った削除や上書きからデータを容易に復元できるようにする機能です。
有効にすると、オブジェクトへの書き込みや削除が行われた際に古いバージョンや削除マーカーが保持され、過去の状態をいつでも取得・復元できるようになります。

（※今回の内容は、AIエンジニアリング講座（AIE2026）の用語集には該当する用語が登録されていません。）

--- trace ---
[tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
[tool return] aws_aws___search_documentation -> {'content': {'result': [{'rank_order': 1, 'title': 'querying-aws-s3', 'skill_description': 'Queries S3 object metadata, …
[tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'What is versioning in Amazon S3'})
[tool return] aws_aws___search_documentation -> {'content': {'result': [{'rank_order': 1, 'title': 'Amazon S3 FAQs', 'context': '#### What is Versioning?\n\nVersioning …
[tool call]   glossary_search_glossary({'query': 'Amazon S3'})
[tool return] glossary_search_glossary -> 用語集に「Amazon S3」は見つかりませんでした。…
[usage] 入力 16,323 tokens / 出力 206 tokens / モデル応答 4 回
- 気づき・疑問：
GPT-4以降、Notion、Gmail、Chromeなど、さまざまなツールを急速に使えるようになった。操作ミスも驚くほど減った。この要因は、モデル自体の性能向上に加えて、MCPの普及もあると考えた。一方で、MCPを使うとトークン数や呼び出し回数が増えるため、費用面の違いは出ると思う。ただし、データ整備などの手間を考えれば、やはり利用したほうがよいと感じた。また、MCPの欠点も気になったため調べたところ、プロンプトインジェクションのリスクと、サーバーの品質のばらつきが挙げられるようだと分かった。講義内容にもあったとおり、サーバーの発行元が信頼できるか、公式かどうかには十分注意する必要があると思った。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装 / 発展
- やったこと：
実装：第3回で作った make_quiz を、app/mcp_server.py で公開した。引数が範囲外とき（例：存在しない回）に、分かりやすいメッセージを返すようにした
発展：claudeのMCP サーバー設定方法を公式ドキュメントから調べ、演習の設定方法との違いを調査した。
- 結果：
実装：出力は以下となり、期待通りの出力を得ることができた。
@yama-k-0129 ➜ /workspaces/lecture-ai-engineering-2026 (lec06) $ uv run python -m app.mcp_agent --trace \
"第99回のクイズを作って"
[server] glossary: コマンドで起動（uv run python -m app.mcp_server）
[server] fetch: コマンドで起動（uvx mcp-server-fetch==2026.11.11 --no-readability-js）
[server] aws: URL に接続（https://knowledge-mcp.global.api.aws）
[model] gemini-3.5-flash-lite
[tools] MCP サーバー（app/mcp_servers.json）
第99回という回は用語集に用意されておりません。現在用意されている回は **第1回、第2回、第3回、第4回、第6回** です。

どの回のクイズを作りますか？ ご希望の回をお知らせください！

--- trace ---
[tool call]   glossary_make_quiz({'lecture': 99})
[tool return] glossary_make_quiz -> 第99回の用語は用語集にありません。用意されている回: 1, 2, 3, 4, 6…
[usage] 入力 5,719 tokens / 出力 77 tokens / モデル応答 2 回

発展：
演習の mcp_servers.json と Claude Code の .mcp.json は、最上位が mcpServers で、その下にサーバー名ごとに設定を書く枠組みと、ローカルサーバー(stdio)を command と args で書く形が同じ。違いはリモートサーバー(aws)の書き方だけで、Claude Code は type を省略した url 付きのエントリを stdio と読んで設定エラーにするため "type": "http" が必要だが、演習のファイルは urlのみ。


- 気づき・疑問：
実装：ツールを使用したため、回答はほぼツールの戻り値として返されたことがわかった。ツールを使うことによりモデルの出力の不確実性を軽減できることがわかった。
発展：
 mcpServers は共通の枠組みであり、書き方をほぼ使い回せることである。ただし、接続方式をどう判定するかという細部は規格の外にあり、サービスごとに異なることがわかった。
また、Claude Code が type の省略を stdio とみなすのは、もともと stdio だけだった設定形式にリモート対応を足した経緯があり、既存の書き方を壊さないためのものだと思った。