# ResellerClub Payment Methods page: mockup

Design mockup only. This is not the live page, and fees may change before launch.

Open `index.html` in any browser. The switch at the bottom changes between the India page and the Global page. It is only for review and will not be on the real site. Add `#global` to the address to open the Global page first.

To see the details still to be confirmed, add `#confirm` to the end of the address.

| File | What it holds |
|---|---|
| `src/content.py` | All page copy: methods, fees, steps, FAQ |
| `src/page.css` / `src/page.js` | Page design and behaviour |
| `src/shell.html` | Header, footer and styles copied from the live site |
| `src/build.py` | Builds `index.html` (run `python src/build.py`) |
| `images/` | Hero image options A to D (D is in use) |
| `CONTENT-CHECK.md` | Where each fact comes from |
| `CHANGELOG.md` | What changed and when |

Do not edit `index.html` by hand. Change the files in `src/` and build again.

## Live link

https://vatsal594.github.io/PaymentGatewayPage/

Only `index.html` is published. To update it, run `python src/build.py`, commit, then run `python src/publish.py`. Links to other pages are off in the mockup so reviewers stay on this page.
