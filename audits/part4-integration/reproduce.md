# Reproduce the Part IV checks

Run from the immutable preview source 46627f05fce7a84b940b1bb8987f8d953e6383fd with Python, Beautiful Soup, Playwright, Chromium and Node available. Use a disposable checkout because the unchanged development gate writes its generated pages and results into the checkout.

```sh
python -B scripts/quality_gate.py --batch textbook --stage development
python -B audits/part4-integration/preview_build.py part4-site
python -B audits/part4-integration/preview_browser.py part4-site "$(git rev-parse HEAD)" local-browser
```

For a separately observed Pages deployment, pass the exact public URL and the pinned source revision to the same browser checker. The preview build keeps Chapters 1–22 and Appendices A–F, validates the internal links in that set, and embeds the checked-out source SHA. The development gate still runs over the full source manifest. The deployment workflow lives only in the separate preview repository.
