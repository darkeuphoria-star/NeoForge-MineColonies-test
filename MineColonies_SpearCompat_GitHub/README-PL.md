# MineColonies 0.7.8 – poprawka rozpoznawania włóczni

To jest nakładka do zbudowania zmodyfikowanego JAR-a w GitHub Actions. Nie jest gotowym modem.

## Co robi
Skrypt znajduje `ModEquipmentTypes.java` i zmienia dokładnie jeden warunek rozpoznawania `ModItems.spear`, tak aby akceptował również:
- `Items.WOODEN_SPEAR`
- `Items.GOLDEN_SPEAR`
- `Items.IRON_SPEAR`

Pozostałe pliki i reguły poziomów wyposażenia pozostają bez zmian.

## Ważne
- Użyj forka repozytorium: https://github.com/Forgotten409/NeoForge-MineColonies-Unofficial
- Najpierw ustaw fork na wersji/commicie odpowiadającym `1.1.1420-port26.1.2-0.7.8`.
- Ta nakładka zakłada, że w źródle istnieje dokładnie jeden warunek `...is(ModItems.spear)` w `ModEquipmentTypes.java`.
- Jeśli skrypt nie znajdzie dokładnie jednego dopasowania, kompilacja przerwie się celowo. Nie będzie zgadywał.
- Build nie został jeszcze uruchomiony ani zweryfikowany w GitHub Actions.

## Jak użyć – bez programowania
1. Zaloguj się do GitHuba.
2. Otwórz repozytorium portu i kliknij **Fork**.
3. W swoim forku przejdź do **Add file → Upload files**.
4. Rozpakuj ten ZIP na komputerze i przeciągnij jego zawartość (folder `.github` i `tools`) do strony Upload files.
5. Zatwierdź przyciskiem **Commit changes**.
6. Otwórz kartę **Actions** w swoim forku. Jeśli GitHub poprosi o włączenie Actions, zaakceptuj.
7. Uruchom workflow **Build MineColonies spear compatibility** przyciskiem **Run workflow**.
8. Po zakończeniu otwórz wykonane zadanie i pobierz artefakt `minecolonies-spear-compat`.

W ZIP-ie z artefaktem powinien znajdować się JAR zbudowany przez `publishJar`. W folderze `mods` kopii BMC6 pozostaw tylko jeden JAR MineColonies.

## Test
Najpierw użyj kopii instancji i kopii świata. Zachowaj oryginalny JAR. Jeśli workflow zakończy się błędem, pobierz log z Actions i prześlij go tutaj.
