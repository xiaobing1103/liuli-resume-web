# 刘立的在线简历

[查看在线简历](https://xiaobing1103.github.io/liuli-resume-web/)

使用 Vue 3、Vue Router 和 Vite。项目摘要在 `src/projects.json`，案例正文在 `src/case-studies.js`，架构、模块及流程图数据在 `src/case-architecture.js`。

## 本地开发

使用 Node.js 22.12 或更高版本和 pnpm 10。

```sh
pnpm install
pnpm dev
pnpm build
```

更新流程图数据后，在装有中文字体的环境运行 `pnpm exec playwright install chromium`，然后运行 `pnpm diagrams`，生成的 PNG 保存在 `public/flows/`。也可以只更新指定案例，例如 `pnpm diagrams lumenwilds`。

## 更新两页 PDF

网页和 PDF 共用 `src/profile.json` 中的联系方式。修改后请重新生成 PDF 并一起提交。

在 `src/projects.json` 中为项目的体验链接设置 `"primary": true`。萤境和英语备考网的案例页与 PDF 从这里读取同一个体验地址。修改地址或简历正文后，在项目根目录运行以下命令并提交生成的 `public/resume.pdf`。

```sh
python -m pip install reportlab fonttools qrcode
python scripts/build-resume.py
```

脚本默认使用 Windows 的 `C:/Windows/Fonts/NotoSansSC-VF.ttf`。在其他环境请将 `RESUME_FONT` 设为 Noto Sans SC 可变字体的 TTF 路径。

## 部署

推送到 `main` 后，GitHub Actions 自动构建并发布 `dist/` 到 GitHub Pages。工作流设置 `PAGES_BASE_PATH=/liuli-resume-web/`。若要在网站上提供 PDF 下载，将可公开的简历保存为 `public/resume.pdf` 并提交。文件缺失时，Pages 版本会隐藏下载入口。

默认构建仍使用原服务器路径 `/resume/` 和同站 PDF 地址 `/resume.pdf`。每个案例会生成独立的 `projects/<id>/index.html`，支持直接打开和刷新。

项目使用 [Resaizu 霓虹作品集](https://github.com/Resaizu/portfolio) 的配色与双色发光描边，保留原 MIT 许可证。图标来自 Lucide。
