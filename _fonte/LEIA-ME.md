# Fonte da landing page KANUT

- `Main.dc.html`: cópia do arquivo-fonte da landing page (artifact de Design "Landing page Kanut", slug 74d52975-b357-4ffe-89ab-5f0d9b4bdf4d, arquivo `project/Main.dc.html`). O artifact é a fonte principal; esta cópia é atualizada a cada publicação.
- `build.py`: gera `index.html` (site oficial) e `teste/index.html` a partir de `Main.dc.html`. Troca `/_blob/<id>` por `assets/<id>.webp|png`. Rodar: `python3 _fonte/build.py` (precisa de Pillow).
- Imagem nova no artifact (`/_blob/<id>`) precisa ser copiada também para `assets/<id>.<ext>`.
- Publicação: GitHub Pages pelo workflow `.github/workflows/pages.yml` a cada push na `main`.
- Regra: mexer só no site. O Portal KANUT (repo portal-kanut) não é alterado por aqui.
