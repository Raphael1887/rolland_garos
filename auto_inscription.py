import pandas as pd
from playwright.sync_api import sync_playwright

# 1. Lecture du fichier Excel
df = pd.read_csv("/workspaces/rolland_garos/mes_infos.csv", sep=";")  # Colonnes attendues : 'email', 'mdp'

URL_SITE = "https://exemple.com/inscription" 

with sync_playwright() as p:
    # headless=False permet de voir le navigateur agir en direct
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    for index, row in df.iterrows():
        print(f"Traitement ligne {index + 1} : {row['email']}")
        page.goto(URL_SITE)

        # Remplissage des champs (à adapter selon les sélecteurs du site)
        page.fill('input[type="email"]', str(row['email']))
        page.fill('input[type="password"]', str(row['mdp']))

        # Pause pour te laisser valider le Captcha / cliquer sur S'inscrire manuellement
        # (ou décommente la ligne suivante pour cliquer automatiquement)
        # page.click('button[type="submit"]')
        
        input("Appuie sur Entrée dans le terminal pour passer à la ligne suivante...")

    browser.close()