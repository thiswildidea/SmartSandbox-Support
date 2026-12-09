# SmartSandbox-Support

Support site for SmartSandbox, published with GitHub Pages from the `main`
branch. The site is a Jekyll markdown site: `index.md`, `privacy.md` and one
manual per language under `help/`.

## Regenerate the manual

The manual is generated from SmartSandbox's own localization tables, so the web
copy always matches the in-app Help page:

```bash
python tools/gen_support.py
```

By default it reads `D:/software/SmartSandbox/src/SmartSandbox`. Pass `--source`
to point at another checkout. The generator writes `help/help-*.md` and copies a
small set of resized screenshots into `help/media/`.

The source outline is `tools/help_source.md`. Lines beginning with `@h1`, `@h2`,
`@h3`, `@p`, `@b`, `@b2`, `@img`, `@raw` and `@hr` are translated by looking up
the Chinese text in `TextKeys.cs` and `Strings/*/Resources.resw` of the app.

---

SmartSandbox 的支持站点，通过 GitHub Pages 从 `main` 分支发布。站点由 Jekyll
Markdown 文件组成：`index.md`、`privacy.md`，以及 `help/` 下每种语言的手册。

## 重新生成手册

手册由 SmartSandbox 自身的本地化表生成，因此网页版与应用内帮助保持一致：

```bash
python tools/gen_support.py
```

默认读取 `D:/software/SmartSandbox/src/SmartSandbox`，可用 `--source` 指向其他
检出目录。生成器会写出 `help/help-*.md`，并复制一组缩小后的截图到 `help/media/`。

大纲源文件是 `tools/help_source.md`。以 `@h1`、`@h2`、`@h3`、`@p`、`@b`、`@b2`、
`@img`、`@raw`、`@hr` 开头的行，会按中文原文在应用的 `TextKeys.cs` 与
`Strings/*/Resources.resw` 中查找对应译文。
