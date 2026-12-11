# Ryan Theleman · AI Portfolio

A Django portfolio for Baylor MIS 4357. It presents six course projects, with CourtClub in the Django slot.

## Run locally

Use Python 3.13 or newer.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open [the local portfolio](http://127.0.0.1:8000/). Migrations add the six project records automatically. To edit project copy after setup, run `python manage.py createsuperuser` and sign in to [Django admin](http://127.0.0.1:8000/admin/).

The site includes selected project visuals and the Homecoming trailer. The collected project sources, recordings and original documents stay in the separate AI_Portfolio_Projects folder. The résumé page draws on Ryan’s November 2026 résumé. The Contact page uses public professional profile links.

## Deploy on Render

1. Push this folder to GitHub with `render.yaml` at the repository root.
2. In Render, choose **New → Blueprint** and select the repository.
3. Apply the Blueprint. It uses a Free web service and creates a fresh SQLite database from the six project records at build time.
4. Open the assigned Render URL after the deployment finishes.

The deployed portfolio is an exhibition copy. Update project content in the repository and redeploy. Edits made directly to the deployed SQLite database would disappear on a service restart. The Free instance can take a minute to wake after sitting idle.
