# Arbetsflöde
# 1. Välj en user story
# 2. Utgå från dess acceptanskriterier (AK)
# 3. Hitta på ett testscenario som täcker in så många AK som möjligt
# 4. Skriv scenariot i kod

# USER STORY
# Som en användare,
# vill jag kunna läsa om "sprint retrospective",
# så att jag vet vad jag ska göra på mötet

# Acceptanskriterier
# [A1] Knappen "sprint retrospective" är synlig om man väljer "Last" i början.
#   (Förutsättning: välj engelska som app-språk)
# [A2] Knappen är osynlig om man väljer något annat i början.
# [A3] När man klickar på knappen "sprint retrospective" ska en ruta med texten
#   "Sprint retrospective" visas.
# [A4] Rutan ska innehålla tre frågor, i en numrerad lista.
# [A5] När man klickar på "the sprint is complete" ska dialogen döljas.

# Testscenario

import re
from playwright.sync_api import Page, expect

url = "https://lejonmanen.github.io/agile-helper/"

def test_read_about_retrospective(page: Page):
    # Testscenario i text:
    # ladda sidan i webbläsaren
    # byt till engelska
    # klicka på "first"-knappen
    # kontrollera att sprint retrospective-knappen inte är synlig [A2]

    # klicka på "choose another day"
    # klicka på "last"-knappen - testas implicit av nästa steg [A1]

    # klicka på "sprint retrospective" - testar [A1] implicit
    # testa explicit att rubriken "sprint retrospective" är synlig [A3]

    # testa att det finns en numrerad lista, <ol> - explicit test
    # testa att det finns exakt tre <li> element som slutar med frågetecken [A4]

    # klicka på "the sprint is complete" för att dölja rutan
    # testa att rubriken "sprint retrospective" inte längre är synlig - explicit test [A5]

    # Testscenario i kod:
    page.set_default_timeout(100) # tips, sätt en default timeout i environment.py
    page.goto(url, timeout=5000)
    page.get_by_test_id("language-en").click()
    page.get_by_test_id("btn-first").click()

    # Två sätt att plocka ut en button baserat på textinnehåll
    retro_regex = re.compile("Sprint retrospective")
    retro_button = page.get_by_role("button").get_by_text(retro_regex)
    # retro_button = page.get_by_role("button", name="Sprint retrospective")

    # Explicit test att button inte är synlig
    expect(retro_button).not_to_be_visible()

    page.get_by_test_id("btn-restart").click()
    page.get_by_test_id("btn-last").click()

    # Det går utmärkt att återanvända locators från tidigare steg i scenariot
    retro_button.click()

    retro_heading = page.get_by_role("heading").get_by_text(retro_regex)
    expect(retro_heading).to_be_visible()

    # Eftersom det inte finns test-id eller parent elements med en specifik roll
    # är vi tvungna att använda CSS-klass. vi utnyttjar att vi vet att
    # "retrospective" är sista boxen av de som har klassen "sprint-ceremony".

    # Alla ol-listor inom sprint-ceremony väljs ut
    # question_list = page.locator(".sprint-ceremony ol")
    question_list = page.locator(".sprint-ceremony").last.get_by_role("list")
    expect(question_list).to_be_visible()

    # Frågetecken räknas som ett wildcard och kan läggas inom en character class [?]
    # för att behandla det som ett vanligt frågetecken.
    regex_is_question = re.compile(".*[?]")
    questions = question_list.get_by_role("listitem").get_by_text(regex_is_question)
    expect(questions).to_have_count(3)

