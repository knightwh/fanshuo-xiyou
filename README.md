# 饭说西游

一顿饭的功夫，带你听一段不一样的西游记。

17 章中文小说，含封面及每章章首插画。

**[在线阅读](https://knightwh.github.io/fanshuo-xiyou/)**

## 阅读

阅读站由原稿与插画自动生成，输出的 `index.html` 可直接双击打开，也可通过 GitHub Pages 在线阅读。无需服务器、外部字体或 JavaScript 依赖。

## 改稿

- `manuscript/01.md` 至 `manuscript/17.md`：UTF-8 正文。首行为 Markdown 章节标题，段落间留空行。
- `assets/cover.png`：封面；`assets/01.png` 至 `assets/17.png`：各章插画。
- `site/template.html`：阅读页面模板。
- `build.py`：生成阅读站，保留原稿段落及标点。

本地运行：

```sh
python3 build.py
python3 -m http.server 8000
```

打开 http://localhost:8000 。

## 发布

将此目录的文件提交到新建 GitHub 仓库的 `main` 分支。在 Settings → Pages 中选择 GitHub Actions 作为发布源；仓库中的 Publish 饭说西游 工作流将在提交时重新生成网站并发布。每次提交改稿后，无需手工生成或上传 HTML，GitHub Actions 将自动重新部署。

该项目只保留正式正文与正式插画，不包含创作过程中的大纲或设定。阅读进度和主题仅保存在读者自己的浏览器。
