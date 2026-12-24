# AI Tool Hunter

An Android-friendly AI-tool discovery website with a scheduled discovery bot.

## What it does
- Search and filter a directory of AI tools.
- Categories: AI Clippers, Video AI, AI Agents, Image AI, Audio AI, Other AI.
- Pricing labels are cautious: the bot never assumes a project is free just because its source code is public.
- Save favourites in the browser on your device.
- A GitHub Actions workflow scans GitHub repositories and public Hugging Face Spaces daily, then updates `data/tools.json`.

## Deploy free using GitHub Pages (Android-friendly)
1. Create or sign in to a GitHub account.
2. Create a new **public** repository named `ai-tool-hunter`.
3. Upload all files and folders from this project, preserving the `.github/workflows` folder.
4. Open repository **Settings → Pages**.
5. Under Build and deployment, choose **Deploy from a branch**, select `main` and `/ (root)`, then Save.
6. Open **Actions** and enable workflows if GitHub asks.
7. Run **Daily AI tool discovery** once using **Run workflow**.
8. In Settings → Pages, open the published website link. It works in Android Chrome.

GitHub Pages is static hosting. GitHub Actions runs the bot on a schedule. The first scheduled scan may take up to a day; use Run workflow to test immediately.

## Sources scanned
- GitHub public repository search API
- Hugging Face public Spaces API

This is a discovery bot, not a full web crawler. It does not scrape private social feeds or bypass logins. Search results are candidates, not endorsements. Tool names, descriptions, pricing, safety and Android compatibility must be checked on the official page.

## Important limitations
- The bot finds public projects and demos, not every commercial AI launch.
- GitHub API limits apply. The workflow uses GitHub's provided token.
- Hugging Face demos may be asleep, unavailable, or require resources.
- Pricing is marked `unknown` unless there is a clear signal such as a public open-source licence; even then, hosting or usage may cost money.
- The site does not run or test AI tools automatically. You can open them and test manually.
- Favourites are saved locally in the browser and do not sync across devices.

## Run discovery manually on a computer
`python bot/discover.py`

No paid API key is required.
