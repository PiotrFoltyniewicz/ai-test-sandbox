# AI Test Sandbox

Mały program do testowania zmian zlecanych przez AI Orchestrator.
Wystarczy Python 3.9 lub nowszy. Program nie korzysta z sieci ani z zewnętrznych pakietów.

```powershell
python app.py "Ala ma kota"
# {"characters": 11, "words": 3, "lines": 1}

python -m unittest discover -s tests -v
```

Program liczy znaki razem ze spacjami, słowa rozdzielone białymi znakami
i wiersze według `str.splitlines()`. Pusty tekst daje trzy zera.

## Liczenie unikalnych słów

Opcjonalna flaga `--unique` dodaje do wyniku JSON pole `unique_words`
z liczbą unikalnych słów. Program porównuje słowa za pomocą `str.casefold()`,
nie rozróżniając wielkości liter. Interpunkcja pozostaje częścią słowa,
dlatego `Kot` i `kot` są tym samym słowem, ale `KOT!` jest innym.

```powershell
python app.py --unique "Kot kot KOT!"
# {"characters": 12, "words": 3, "lines": 1, "unique_words": 2}
```

Dla pustego tekstu `unique_words` wynosi `0`. Bez flagi `--unique`
program nie dodaje tego pola do wyniku.

## Testowanie z AI Orchestrator

W panelu **Set up project** wskaż katalog tego repozytorium, gałąź `main`
i repozytorium GitHub `PiotrFoltyniewicz/ai-test-sandbox`. Konfigurację
i bazę stanu trzymaj poza tym katalogiem. Lokalna kontrola `check` wymaga
czystego drzewa roboczego i sprawdza adres `origin` bez łączenia się z GitHubem.

W testach offline można przekazać agentowi symulującemu architekta jeden
z poniższych obiektów JSON jako wynik planowania.

| Przykład | Oczekiwane zachowanie |
| --- | --- |
| [unique.json](examples/unique.json) | Kompletne wymagania dla nowej flagi `--unique`. Zadanie może przejść do implementacji. |
| [needs-input.json](examples/needs-input.json) | Brakuje zasad obliczania czasu czytania. Orkiestrator powinien zadać dwa pytania i wstrzymać zadanie przed utworzeniem gałęzi. |

Panel nie importuje tych plików automatycznie. Jeśli konfigurujesz wykonawcę
testów, polecenie walidacji w formacie listy argumentów to
`["python", "-m", "unittest", "discover", "-s", "tests", "-v"]`.
