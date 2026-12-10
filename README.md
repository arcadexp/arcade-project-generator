# ARCADE PROJECT GENERATOR

A no-login FastAPI website that takes a visitor's first and last name and returns a personalized, editable DOCX based on the supplied `Biswajit Project.docx` template. It uses Python's standard `random` module and Pillow; no AI API, database, or paid document service is used.

## Project structure

- `app.py` — FastAPI website and `/generate` download endpoint.
- `generator.py` — randomized exercise data, screenshot rendering, and DOCX package editing.
- `master_template.docx` — original Word template supplied with the project.
- `static/index.html` — responsive visitor interface.
- `requirements.txt` — Python dependencies.
- `generated/` — temporary generated files (not the master template).

## Run locally

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://127.0.0.1:8000

The generator requires a TrueType DejaVu Sans font. Linux deployments commonly have it at `/usr/share/fonts/truetype/dejavu`. If your host uses another location, edit `FONT_DIR` in `generator.py` to the installed DejaVu font directory.

## How it works

The backend copies the original DOCX ZIP package and replaces only the screenshot media files used by Questions 1–5, 8, and 9. The original Word document structure, editable text, image relationships, and untouched Question 6 and 7 screenshots remain in the template package. Question 1 uses first name and last name as the original `name` and `title` values. Questions 2–5 and 8 use newly generated values. Question 9 creates five rows, with the visitor's first name in row 1 and four randomly selected names in the remaining rows.

Each request gets a unique temporary file. The response deletes that file after it is sent. The master template is never modified or exposed by a public route.

## Deploy free (example: Render free web service)

Free hosting availability, quotas, sleep behavior, and supported regions can change. Check the provider's current pricing and service documentation before deploying. A free web service may sleep when idle and its local filesystem is temporary; this application does not rely on persistent generated files.

1. Create a GitHub account and a new **public or private** repository named `arcade-project-generator`.
2. Extract this ZIP on your computer.
3. In the extracted project folder, run:

   ```bash
   git init
   git add .
   git commit -m "Initial ARCADE Project Generator"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/arcade-project-generator.git
   git push -u origin main
   ```

   Replace `YOUR_USERNAME` with your GitHub username. Alternatively, create the repository on GitHub and use **Add file → Upload files** to upload the project files and folders.

4. Sign in to Render and choose **New → Web Service**, then connect the GitHub repository.
5. Choose a Python runtime if prompted. Set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
6. Select an available free instance type if Render currently offers one for your account/region, then deploy.
7. When deployment completes, open the `onrender.com` URL shown on the service page. That is the public website URL.

### Hosting notes

- Free-tier availability and limits change; confirm them on the provider's pricing page at deployment time.
- Free web services may spin down after inactivity, so the first visit after idle time can take longer.
- Local temporary files are ephemeral. That is fine here: generated files are disposable and the master DOCX is bundled with the application.
- A deployment must include `master_template.docx` in the repository. Do not remove it or put it in the public `static` folder.
- The public visitor needs no GitHub, Render, or website account.

## Validation and limitations

The generator was exercised locally with Nandini Pamanick, Ayushi Biswas, and Rudrani Roy. The FastAPI home page and download endpoint returned successfully; invalid empty-name input returned HTTP 422. Generated DOCX ZIP integrity was checked, and the Question 6 and 7 screenshot assets were verified unchanged. LibreOffice rendered both the original template and a generated sample as exactly 9 pages. Two generations using the same name produced different random values. The original DOCX package is the source of truth; exact Word pagination can vary by Word/LibreOffice version and installed fonts. The source template contains no visible student cover page or editable student-name field: the name is personalized in Question 1 and in the first SQL record, matching the supplied template's name-bearing locations.
