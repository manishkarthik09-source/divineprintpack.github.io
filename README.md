# Divine Print Pack website

A static website for Divine Print Pack: custom monocartons and kappa rigid boxes, New Delhi. It is plain HTML, CSS and JavaScript, so it runs free on GitHub Pages.

## Pages

| File | Page |
| --- | --- |
| index.html | Home: rigid box that opens on scroll, real work, exploded box, finishes, FAQ |
| work.html | Our work: photo gallery of boxes made |
| monocartons.html | Monocartons |
| rigid-boxes.html | Kappa rigid boxes |
| finishes.html | Finishes, with a live preview on 3D cartons |
| design.html | Design your box: live 3D builder that sends the design to WhatsApp |
| industries.html | Industries |
| guide.html | Packaging buying guide (helps Google rank the site) |
| contact.html | Quote form that opens WhatsApp with the details filled in |
| hindi.html | Hindi home page |
| privacy.html, terms.html | Privacy policy and terms |
| 404.html | Page not found |

The `brand` folder holds the logo files and `photos` holds the edited work photos (captions are in `PHOTOS` in build.py). `build.py` makes every page. `three-scenes.js` draws the realistic 3D using three.js, loaded from cdnjs; on browsers without WebGL the simpler CSS 3D shows instead.

## Opening the pages from your computer

The 3D cartons that use real photos load only when the site is hosted (GitHub Pages) or opened as the single file. If you double-click `index.html` from a folder, the browser blocks those photos for security and the cartons show plain.

## Change details

1. Open `build.py` and edit `CONFIG` at the top: phone, WhatsApp, email, address, hours, minimum order, delivery time.
2. Add the Google Maps link to `"maps"` when it is ready. It appears in the footer.
3. After buying the domain, put it in `"domain"`, for example `https://www.divineprintpack.com`.
4. Run `python3 build.py` (needs Python 3). Every page is rebuilt.

## The quote form

The form opens WhatsApp with the customer's request already written, addressed to the WhatsApp number in `CONFIG`. To receive requests by email as well, create a free form at formspree.io and paste its address into `"form_endpoint"`, then rebuild.

## Put it online with GitHub Pages

1. Create a free account at github.com, ideally in the company's name.
2. Click **New repository**. Name it `divineprintpack.github.io` if the account is called `divineprintpack`, or any name such as `website`. Keep it **Public** and create it.
3. Click **uploading an existing file**, drag in every file and the `brand` folder (and `.nojekyll`), then click **Commit changes**.
4. Open **Settings, then Pages**. Under **Build and deployment** choose **Deploy from a branch**, branch **main**, folder **/ (root)**, and save.
5. In a minute or two the site is live at `https://divineprintpack.github.io/` (or `https://<account>.github.io/website/`).

## Connect a domain later

1. Buy the domain from GoDaddy, Hostinger, Namecheap or BigRock.
2. In the repository open **Settings, then Pages, then Custom domain**, enter `www.yourdomain.com` and save.
3. At the domain seller, add a **CNAME** record: name `www`, value `<account>.github.io`. Add four **A** records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
4. When it connects (usually within an hour), tick **Enforce HTTPS**.
5. Update `"domain"` in `build.py`, rebuild and upload again.

## After launch

- Create a Google Business Profile with the same name, address and phone.
- Submit `sitemap.xml` in Google Search Console.
- List the business on IndiaMART and TradeIndia with a link to the site.
