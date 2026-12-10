# SmartSandbox
Podręcznik użytkownika SmartSandbox · Treść automatycznie przełącza się wraz z językiem interfejsu

*[English](help-en-US.md) · [Čeština](help-cs.md) · [Deutsch](help-de.md) · [Español](help-es.md) · [Français](help-fr.md) · [Italiano](help-it.md) · [日本語](help-ja.md) · [한국어](help-ko.md) · [Polski](help-pl.md) · [Português (Brasil)](help-pt-BR.md) · [Русский](help-ru.md) · [Türkçe](help-tr.md) · [简体中文](help-zh-Hans.md) · [繁體中文](help-zh-Hant.md)*


## szybki start
- Obiekt działki
  - Wybierz strzałkę, trasę, obszar, tekst lub znak na pasku narzędzi, a następnie kliknij mapę zgodnie z monitem, aby dokończyć rysowanie.
- Przełącz widok
  - Użyj „Widok”, aby przełączać pomiędzy 2D / 3D / podzielonym ekranem; w 3D możesz dostosować teren, oświetlenie i pogodę.
- Stół do cięcia piasku
  - Otwórz „Piaskownicę fizyczną”, wytnij bieżący zakres mapy na częściową scenę 3D i dostosuj współczynnik przesady i styl podstawowy.
- Zagraj w dedukcję
  - Ustaw okres obiektu i klatki kluczowe obiektywu na osi czasu, kliknij przycisk odtwarzania lub naciśnij spację, aby rozpocząć dedukcję.

![Przegląd interfejsu](media/overview.png)


## Przegląd interfejsu
Okno podzielone jest na pięć części od góry do dołu. Znajomość ich może pomóc w szybszym zakończeniu kreślenia i dedukcji.
- Pasek tytułu: ikona aplikacji, strona poprzednia/główna/następna, ustawienia, pomoc i przycisk aktualizacji, który pojawia się tylko wtedy, gdy dostępna jest nowa wersja.
- Pasek narzędzi: Plik, Cofanie i Ponawianie, Narzędzia do rysowania, Oś czasu, Prezentacja, Pozycjonowanie, Piaskownica i Środowisko.
- Obszar roboczy mapy: mapa 2D u góry i scena 3D u dołu. Możesz użyć opcji „Widok”, aby przełączyć się na pojedynczy ekran lub podzielony ekran.
- Prawy panel właściwości i oś czasu: Edytuj właściwości po wybraniu obiektu; oś czasu kontroluje okres pojawiania się obiektu i klatki kluczowe obiektywu.

## Szybki przegląd paska narzędzi
Poniższy obrazek przedstawia pasek narzędzi u góry aplikacji. W tabeli przedstawiono każdą ikonę w kolejności od lewej do prawej; w przypadku narzędzi do rysowania kliknij mapę po wyświetleniu monitu, aby wybrać punkt, naciśnij klawisz Esc, aby anulować i naciśnij klawisz Enter, aby zakończyć.

![Szybki przegląd paska narzędzi](media/toolbar.png)

### Pliki i dane
- Plik
  - Nowy, otwieraj, zapisuj, importuj i eksportuj
- Zapisz / Cofnij / Ponów
  - Zapisz bieżącą piaskownicę; cofnąć lub przywrócić poprzednią operację (Ctrl+S / Ctrl+Z / Ctrl+Y).

### narzędzia do rysowania
- Wybierz
  - Wybierz i przesuń obiekt; naciśnij klawisz Delete, aby usunąć zaznaczony obiekt.
- strzałka
  - Kliknij najpierw końcówkę strzałki, a następnie końcówkę strzałki, która jest odpowiednia do wskazania jednokierunkowego kierunku działania.
  - Kliknij kolejno więcej niż 3 punkty kontrolne, aby narysować zakrzywioną ścieżkę.
- jaskółczy ogon / szczypce
  - Użyj wielu punktów kontrolnych, aby narysować specjalne strzałki, aby wyrazić znaczenia taktyczne, takie jak okrążanie i flankowanie.
- trasa
  - Klikaj kolejno wiele punktów, aby utworzyć polilinię odpowiednią do reprezentowania ścieżek podróży i linii zaopatrzenia.
- obszar
  - Kliknij na więcej niż 3 wierzchołki, aby utworzyć twarz, która służy do zaznaczenia obszaru odpowiedzialności, zakresu lub obszaru sytuacji.
- tekst
  - Kliknij, aby umieścić etykietę na mapie, a zawartość i styl tekstu można modyfikować w prawym panelu.
- znak
  - Kliknij, aby umieścić znak kropki i zmienić styl ikony z biblioteki symboli.
- Ścieżka GPX
  - Importuj pliki GPX i nakładaj na mapę zebrane zewnętrznie trajektorie.

### Oś czasu i dedukcja
- oś czasu
  - Pokaż lub ukryj oś czasu odliczeń oraz ustaw okresy obiektów i klatki kluczowe ujęć.
- Prezentacja
  - Odtwórz dedukcję na pełnym ekranie, odpowiednim do raportowania i prezentacji.

### Widoki i sceny
- Pozycjonowanie
  - Menu pozycjonowania udostępnia trzy metody: uzyskanie lokalizacji urządzenia, wprowadzenie współrzędnych szerokości i długości geograficznej oraz wyszukiwanie według nazwy miejsca (usługa bezpłatna, nie wymaga klucza API).
- stół z piaskiem
  - Otwórz „Piaskownicę fizyczną”, wytnij bieżący zakres mapy na częściową scenę 3D i dostosuj współczynnik przesady i styl podstawowy.
- Środowisko
  - Dostosuj oświetlenie, cienie i pogodę w scenach 3D.
- mapa bazowa
  - Przełączaj się między terenem, zdjęciami, ulicami, ciemnymi lub niestandardowymi mapami bazowymi.
- tryb przeglądania
  - Użyj „Widok”, aby przełączać pomiędzy 2D / 3D / podzielonym ekranem; w 3D możesz dostosować teren, oświetlenie i pogodę.

![narzędzia do rysowania](media/draw.png)


## Trzy metody pozycjonowania
- Lokalizacja urządzenia
  - Uzyskaj aktualną lokalizację i przejdź przez usługę pozycjonowania systemu. Przy pierwszym użyciu musisz autoryzować pozwolenie na lokalizację.
- Koordynowanie pozycjonowania
  - Wprowadź szerokość i długość geograficzną, aby doskoczyć do celu, lub przełącz się w tryb umieszczania znacznika, aby utworzyć znacznik o określonych współrzędnych.
- Pozycjonowanie nazwy miejsca
  - Wprowadź nazwę miejsca, aby wyszukać i skoczyć; wyszukiwanie nazw miejsc opiera się na usługach ArcGIS i wymaga dostępnego połączenia sieciowego.

![Trzy metody pozycjonowania](media/locate.png)


## Widoki i sceny
Naciśnij klawisz V, aby przełączać się między mapami 2D, scenami 3D i widokami na podzielonym ekranie; zasięg kamer po obu stronach pozostaje zsynchronizowany przy podzielonym ekranie.
- Mapa 2D
- Scena 3D
- Widok podzielonego ekranu
Scena 3D obsługuje rzeźbę terenu, obrazy i mapy bazowe ulic; nachylenie i orientację kamery można dostosować w obszarze wyświetlania pozycji na pasku narzędzi.

## Fizyczny stół z piaskiem
Tabela piasku dzieli bieżący zakres map 2D na częściową scenę 3D, co ułatwia obserwację relacji przestrzennych między terenem a wykresem.
- Przełącznik: Po włączeniu piaskownica generowana jest zgodnie z aktualnym zasięgiem mapy; zmiana zakresu może spowodować jego ponowne przycięcie. Przeskalowanie terenu: Zwiększa różnice wzniesień od 1 do 5 razy.
- Podstawa: Można wyświetlić ściany boczne i wybrać kolor; kolor tła służy do wyróżnienia fabuły. Po regulacji na pasku stanu wyświetli się rzędna środka stołu, co ułatwi weryfikację.
- Uwaga: przełączenie piaskownicy spowoduje odbudowanie sceny 3D i może zaistnieć potrzeba ponownego ustawienia kamery.

![Fizyczny stół z piaskiem](media/table.png)


## środowisko i pogoda
- Oświetlenie: Ustaw datę i godzinę, a pozycja słońca zmienia się wraz z datą i godziną; możesz włączyć cienie i dostosować ich intensywność oraz ustawić animacje okresowe.
- Pogoda: pięć efektów: słonecznie, pochmurno, deszcz, śnieg, mgła, regulowana intensywność. Globalna scena 3D wykorzystuje natywną pogodę; fizyczna piaskownica jest symulowana za pomocą nakładki ekranowej.
- Pogoda i oświetlenie wpływają jedynie na krajobraz sceny i nie wpływają na dane dotyczące kreślenia ani położenie geograficzne.

## Oś czasu i dedukcja
- Okres obiektu: Po wybraniu obiektu ustaw godzinę rozpoczęcia i zakończenia. Podczas odtwarzania obiekt będzie się pojawiał lub ukrywał zgodnie z ustawionym okresem.
- Klatki kluczowe obiektywu: rejestruj położenie, nachylenie i orientację obiektywu w określonym momencie i automatycznie płynnie przechodź między klatkami kluczowymi podczas odtwarzania.
- Aby odtworzyć/wstrzymać, naciśnij spację; przycisk stop powraca do punktu początkowego; „Demonstracja” odtwarzana jest w trybie pełnoekranowym, odpowiednim do prezentacji.

![Oś czasu i dedukcja](media/timeline.png)


## Pliki i dane
- Utwórz nowy, aby wyczyścić bieżącą piaskownicę; otwórz i załaduj zapisany projekt; zapisz (Ctrl+S), aby zapisać obiekty wydruku, ustawienia piaskownicy i środowiska do pliku lokalnego.
- Obsługuje importowanie plików trajektorii GPX; dane zapisywane są lokalnie i nie będą automatycznie przesyłane na serwer.

## Wymagana subskrypcja
Miesięczna subskrypcja SmartSandbox obejmuje zapisywanie i otwieranie sandboxów, układy wydruku oraz nagrywanie wideo. Zasubskrybuj, aby nadal korzystać z tej funkcji.
- Bez subskrypcji znaku wodnego nie można wyłączyć, a jego natężenie pozostaje maksymalne. Zasubskrybuj, aby go wyłączyć lub osłabić.
- Microsoft Store jest teraz niedostępny (wersja programistyczna lub jeszcze nieopublikowana). Zainstaluj wersję ze sklepu i spróbuj ponownie.
- Subskrypcja aktywna
- Subskrypcja nie została ukończona. Spróbuj ponownie później.

## Konfiguracja i personalizacja
Kliknij koło zębate na pasku tytułu, aby wejść do ustawień: możesz zmienić język i motyw interfejsu, skonfigurować znaki wodne, ustawić ikony uruchamiania i paska zadań oraz wyświetlić informacje diagnostyczne.
Zmiana języka i motywu zaczyna obowiązywać natychmiast; tekst interfejsu (w tym ta strona) zmieni się w zależności od wybranego języka.

![Konfiguracja i personalizacja](media/settings.png)


## Klawisze skrótów
- Ctrl + Z
  - Cofnij poprzednią czynność
- Ctrl + Y
  - Wykonaj ponownie cofniętą czynność
- Ctrl + S
  - Zapisz bieżący projekt
- Delete
  - Usuń wybrane obiekty
- R
  - Odwróć kierunek strzałki
- Enter
  - Zakończ bieżący rysunek
- Esc
  - Anuluj rysowanie lub zaznaczanie
- Space
  - Odliczanie odtwarzania/pauzy
- V
  - Przeglądaj widoki

## Często zadawane pytania

### Mapy ładują się powoli po raz pierwszy?
Pobieranie mapy bazowej i danych terenu przy pierwszym uruchomieniu jest normalnym zjawiskiem. potem znacznie przyspieszy.

### Nie można wyświetlić wyszukiwania nazw miejsc lub mapy bazowej?
Sprawdź połączenie sieciowe; zarówno wyszukiwanie map bazowych, jak i nazw miejsc korzysta z bezpłatnych usług w sieci publicznej i nie wymaga konfigurowania klucza API.

### Nie widzisz zmiany po dostosowaniu przeskalowania terenu?
Proszę potwierdzić, że piaskownica jest włączona; przesada oddziałuje na płytki elewacyjne, a zmiana na terenach płaskich nie jest oczywista. Do weryfikacji można wykorzystać wartość wysokości na pasku stanu.

### Efekt pogody w piaskownicy nie jest oczywisty?
Stół z piasku to scena lokalna, lokalna pogoda nie jest dostępna, a obrazy pogody są symulowane w sposób nałożony; możesz spróbować zwiększyć intensywność.

### Dlaczego na pasku tytułowym nie ma przycisku aktualizacji?
Pojawi się tylko wtedy, gdy sklep z aplikacjami wykryje nową wersję; przycisk zostanie ukryty, jeśli najnowsza wersja jest już dostępna.

![pomóc](media/help.png)


---
[Support home](../index.md) · [隐私政策](../privacy.md)
