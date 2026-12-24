# HomeAI

[English](README.md) · **Polski**

Inteligencja domu dla [Home Assistanta](https://www.home-assistant.io/). HomeAI zauważa, co się zmienia w domu,
ocenia, jak poważna jest sprawa i kto jest potrzebny, samo naprawia, co się da, a ludzi powiadamia tylko wtedy, gdy
naprawdę potrzebny jest człowiek. AI jest opcjonalne: HomeAI działa w zwykłym kodzie, a poziomy AI dodają ocenę,
rozmowę i uczenie, gdy je dodasz.

![HomeAI na pulpicie Home Assistanta](docs/images/pl/01-dashboard.jpg)

<sub>Wszystkie zrzuty pochodzą z domu demonstracyjnego z Home Assistantem, HomeAI 1.1 i lokalnym modelem zgodnym z
API OpenAI.</sub>

## Spis treści

- [Co robi HomeAI](#co-robi-homeai)
- [Wymagania](#wymagania)
- [Instalacja](#instalacja)
- [Pierwsza konfiguracja](#pierwsza-konfiguracja)
- [Dodanie AI (opcjonalnie)](#dodanie-ai-opcjonalnie)
- [Instrukcja](#instrukcja):
  [Sprawy](#sprawy) · [Zgody](#zgody) · [Rozmowa](#rozmowa) · [Plan](#plan) · [Obecność](#obecność) ·
  [Uczenie i pamięć](#uczenie-i-pamięć) · [Reguły](#reguły) · [Dziennik](#dziennik) · [Ustawienia](#ustawienia) ·
  [AI](#ai)
- [Karty na pulpit](#karty-na-pulpit)
- [Motywy](#motywy)
- [Na telefonie](#na-telefonie)
- [Kalendarze](#kalendarze)
- [Ogrzewanie](#ogrzewanie)
- [Encje](#encje)
- [Usługi i automatyzacje](#usługi-i-automatyzacje)
- [Co HomeAI może zrobić samo](#co-homeai-może-zrobić-samo)
- [Etykiety](#etykiety)
- [Prywatność](#prywatność)
- [Dla innych integracji](#dla-innych-integracji)
- [Problemy i pytania](#problemy-i-pytania)
- [Dokumentacja](#dokumentacja)
- [Rozwój i licencja](#rozwój-i-licencja)

## Co robi HomeAI

- **Zauważa.** Wykrywanie spraw bezpieczeństwa (zalanie, dym, gaz, czad), ochrony (drzwi, okna, bramy i zamki
  otwarte, gdy nikogo nie ma albo wszyscy śpią), urządzeń, które przestały odpowiadać, integracji, które nie
  wstały, kopii zapasowych, aktualizacji, błędów w logu, internetu, baterii, materiałów eksploatacyjnych, roślin i
  ich podlewania, milczących czujników, klimatu w pomieszczeniach, rozbieżnych czujników, świateł w pustym domu,
  okien otwartych przy grzaniu, hubów i mostków (Zigbee2MQTT i każdy hub, przez który łączą się inne urządzenia),
  nietypowych wartości względem wyuczonych norm, sygnałów z innych integracji oraz Twoich własnych reguł dodanych na stronie integracji.
- **Rozumie.** Sygnały składają się w *sprawy*: powiązane sygnały są łączone (hub offline tłumaczy wszystkie
  urządzenia za nim, brak internetu tłumaczy urządzenia chmurowe), chwilowe skoki są pomijane, a każda sprawa ma
  cykl życia (oczekuje, otwarta, wygasa, rozwiązana).
- **Ocenia, kto jest potrzebny.** Każda sprawa dostaje wagę (od 0 informacja do 4 krytyczna), pilność i to, kto jest
  potrzebny: nikt, domownik, administrator albo fachowiec. Etykiety krytyczne, obecność i dotychczasowe reakcje
  domowników ją korygują; bezpieczeństwa nigdy się nie obniża.
- **Najpierw naprawia.** Scenariusze napraw (przeładowanie integracji, odczekanie na jej ponowienie, ponowienie
  kopii, restart dodatku, sugerowane akcje) ruszają, zanim ktokolwiek zostanie powiadomiony. Akcje ochronne
  (zamknięcie zaworu wody przy zalaniu) działają od razu na oznaczonych encjach, a ludzie dostają informację.
- **Powiadamia właściwe osoby.** Drabiny eskalacji dla każdej wagi, odbiorcy zależni od obecności i snu, przyciski
  na telefonie (*Wiem*, *Zajmę się*, *Wycisz*), dzienne limity, podsumowanie, mowa i kanał zdarzeń dla własnych
  wyświetlaczy.
- **Działa bezpiecznie.** Jedna polityka ryzyka (R0 odczyt … R6 nieodwracalne) dla ludzi, autonomii, planu, napraw
  i AI. Akcje autonomiczne wykonuje osobny użytkownik `HomeAI`; są sprawdzane, zapisywane w dzienniku zdarzeń i
  można je cofnąć.
- **Planuje.** Plan domu (akcje i przypomnienia: raz, codziennie, w wybrane dni, według wschodu i zachodu słońca),
  wyjątki obecności (wyjazdy, goście, praca z domu) i prośby „powiedz mi, kiedy…”.
- **Grzeje według harmonogramów termostatów.** Termostaty, które mówią kontraktem harmonogramu HomeAI (np. Heat
  Zones), mają własny harmonogram tygodniowy; HomeAI dokłada nadpisania na czas z obecności (wyjazd, goście, praca z
  domu, choroba, pusty dom, ktoś przy biurku) i proponuje zmiany harmonogramu z nawyków, które zatwierdza
  administrator.
- **Myśli, gdy mu pozwolisz.** Trzy opcjonalne poziomy AI: P1 – tani albo lokalny mózg na co dzień; P2 – śledczy z
  narzędziami; P3 – arbiter najtrudniejszych decyzji. Budżety, poziomy prywatności i twarda zasada, że AI nigdy nie
  działa poza polityką.
- **Uczy się.** Normy dla każdej godziny tygodnia, nawyki proponowane do planu (zapisywane dopiero po akceptacji),
  pamięć faktów i preferencji, wnioski z cofnięć i odmów, przegląd tygodniowy.
- **Konfigurowalne z interfejsu, tam gdzie Home Assistant trzyma rzeczy.** Każdy próg, opóźnienie, limit, kanał i
  model to pole w opcjach integracji (*Konfiguruj*): ponad 300 ustawień, wiele z nich osobno dla piętra,
  pomieszczenia, urządzenia, encji albo osoby. Reguły i połączenia z AI to wpisy integracji, pamięć to lista zadań,
  dziennik jest w Aktywności. Zobacz [docs/settings.md](docs/settings.md).

## Wymagania

- Home Assistant **2026.11** lub nowszy.
- Aplikacja Home Assistant Companion na telefonach, które mają dostawać powiadomienia (HomeAI znajdzie je samo).
- Opcjonalnie: klucz API Anthropic i/lub serwer zgodny z API OpenAI (Ollama, llama.cpp, vLLM, LM Studio,
  OpenRouter…) dla poziomów AI.

## Instalacja

**Przez HACS**

1. Otwórz HACS → ⋮ → *Własne repozytoria*, dodaj `https://github.com/lukasz-wieckowski/homeai`, kategoria **Integracja**.
2. Znajdź **HomeAI** w HACS, zainstaluj i uruchom Home Assistanta ponownie.

**Ręcznie**

1. Skopiuj `custom_components/homeai` do `config/custom_components/` swojego Home Assistanta.
2. Uruchom Home Assistanta ponownie.

## Pierwsza konfiguracja

**Ustawienia → Urządzenia oraz usługi → Dodaj integrację → HomeAI.** Kreator pyta o trzy rzeczy:

| Krok | Co oznacza |
|---|---|
| Język | Język komunikatów HomeAI (polski albo angielski). *Auto* bierze język Home Assistanta. |
| Dane wysyłane do AI w chmurze | *Standardowe* – nazwy urządzeń, pomieszczeń i osób; *Minimalne* – osoby i pomieszczenia zastąpione neutralnymi etykietami; *Pełne* – także tytuły wydarzeń z kalendarzy. Nic nie jest wysyłane, dopóki nie dodasz poziomu AI w chmurze. |
| Domownicy | Rola każdej osoby. **Administratorzy** zatwierdzają ryzykowne akcje i zmiany konfiguracji; **domownicy** dostają powiadomienia i mogą zatwierdzać akcje komfortu i urządzeń; **goście** i osoby **pomijane** nie są traktowane jak mieszkańcy. |

Po kreatorze:

- W pasku bocznym pojawiają się trzy panele: **HomeAI** (sprawy i prośby o zgodę; tu otwierają się powiadomienia),
  **Plan domu** (plan i obecność) i **Rozmowa**. Ustawienie *Które panele* wybiera, które z nich HomeAI dodaje; każdy
  może też ukryć dowolny w swoim pasku.
- Wszystko inne jest tam, gdzie Home Assistant trzyma takie rzeczy. W **Ustawienia → Urządzenia oraz usługi →
  HomeAI**: **Konfiguruj** to wszystkie ustawienia, **Dodaj regułę** to własne wykrywanie, **Dodaj poziom AI** to AI.
  Lista zadań **Pamięć** trzyma to, co HomeAI pamięta, a **Aktywność** pokazuje, co HomeAI zrobiło i dlaczego.
- Przez pierwsze **14 dni** (ustawienie *Okres obserwacji*) HomeAI tylko *obserwuje* akcje komfortu, urządzeń
  i napraw systemu, które wykonałoby albo zaproponowało samo: dziennik pokazuje, co by zrobiło, i nikt nie dostaje
  próśb o zgodę. Wykrywanie spraw, powiadomienia i akcje ochronne na oznaczonych encjach działają od pierwszego dnia.
- HomeAI tworzy [etykiety](#etykiety), którymi oznaczasz encje i urządzenia, żeby powiedzieć mu, co jest ważne.

## Dodanie AI (opcjonalnie)

Na stronie integracji wybierz **Dodaj poziom AI**. Wybierz poziom i dostawcę; połączenie jest sprawdzane bez
wydawania tokenów.

![Integracja HomeAI z poziomem AI](docs/images/pl/16-integration.jpg)

![Dodawanie poziomu AI](docs/images/pl/17-add-tier.jpg)

| Poziom | Do czego | Dobry wybór |
|---|---|---|
| **P1** mózg na co dzień | Ocena spraw, których reguły nie zrozumiały w pełni, rozmowy, podsumowanie | mały model lokalny (Ollama `qwen3`) albo tani model w chmurze |
| **P2** śledczy | Poważne albo niejasne sprawy: czyta stany, historię i logi narzędziami | mocniejszy model |
| **P3** arbiter | Spory między P1 i P2, zgody na akcje R4+, nieudane naprawy | najmocniejszy model, używany rzadko |

Każde połączenie ma **priorytet** (kilka połączeń może obsługiwać jeden poziom; niższy jest próbowany pierwszy, więc
model lokalny może być pierwszy, a chmurowy zapasowy), własny poziom **prywatności**, opcjonalne ceny i opcjonalne
limity: **najdłuższa odpowiedź**, **limit czasu** i **budżet dzienny**. Połączenie, które wyczerpało budżet
dzienny, jest pomijane i odpowiada następne. Budżety dzienny i miesięczny dla całego HomeAI są w opcjach (*Konfiguruj →
AI*) i w encjach `number.homeai_ai_budget_daily` i `number.homeai_ai_budget_monthly`; wydatki to
`sensor.homeai_ai_cost_today` i `sensor.homeai_ai_cost_month` (każdy z budżetem w atrybucie).

## Instrukcja

Panele HomeAI pokazują to, co wymaga ludzi: skrzynkę spraw, plan i rozmowę. Listy to jedna powierzchnia na grupę,
z wierszem na każdą pozycję: co, gdzie i kiedy. Dotknij wiersza, żeby zobaczyć dlaczego i co możesz zrobić; edytory
otwierają się jako arkusz nad listą (na telefonie od dołu). Zarządzanie HomeAI odbywa się w miejscach samego Home
Assistanta, opisanych od [Uczenia i pamięci](#uczenie-i-pamięć).

### Sprawy

![Sprawy](docs/images/pl/02-situations.jpg)

Panel **HomeAI**: najpierw zgody, które czekają na Ciebie, potem wszystko, co wymaga uwagi, od najpoważniejszych,
i to, co jest tylko do wiadomości. Każda sprawa pokazuje:

- **wagę**: 0 informacja (tylko dziennik), 1 niska (wystarczy podsumowanie), 2 średnia (ktoś dzisiaj), 3 wysoka
  (ktoś teraz), 4 krytyczna (tylko bezpieczeństwo, zagrożenie dla ludzi: zalanie, dym, gaz, czad; budzi domowników). Inne sprawy,
  także otwarte okno, gdy nikogo nie ma, są najwyżej wysokie (3);
- co się stało i **radę**; z AI także **Dlaczego** (uzasadnienie modelu) i ponumerowane **kroki**;
- **HomeAI naprawia**, gdy działa scenariusz naprawy; ludzie dowiadują się tylko wtedy, gdy się nie uda.

Twoje reakcje:

| Przycisk | Co robi |
|---|---|
| **Wiem** | Wiesz o sprawie. Drabina powiadomień przestaje eskalować. |
| **Zajmę się** | Bierzesz sprawę. Inni przestają dostawać powiadomienia, naprawy się zatrzymują. |
| **Wycisz** | Cisza na jakiś czas (ustawienie *Wycisz na*); wraca, jeśli sprawa trwa. |
| **To nie problem** | Odrzucasz sprawę. Jej sygnały są wyciszone na kilka dni, a HomeAI uczy się, że to u Ciebie normalne. Alarm bezpieczeństwa (dym, gaz, woda) milczy tylko do końca tego alarmu. |

Sprawa rozwiązuje się sama, gdy jej sygnały znikną; ostatnio rozwiązane są na dole listy.

### Zgody

![Zgody](docs/images/pl/03-approvals.jpg)

Prośby, które czekają na Ciebie, są na górze panelu **HomeAI**; ostatnie decyzje na jego dole.

Gdy akcja przekracza to, co proszący albo HomeAI może zrobić sam, powstaje prośba o zgodę: akcje komfortu i
urządzeń (R1–R2) może zatwierdzić każdy domownik, systemowe i konfiguracyjne (R3+) tylko administrator. Prośba mówi,
co się stanie, kto prosi i kiedy wygasa. Zatwierdzasz albo odmawiasz tutaj albo przyciskami w powiadomieniu na
telefonie. Akcje nieodwracalne (R6) nigdy nie są zatwierdzane automatycznie.

Czekają tu też dwa inne rodzaje próśb, bez powiadomienia i bez wygasania: **fakt, który HomeAI zauważyło**
(*Zapamiętać: …*; zatwierdź, żeby trafił do pamięci, odrzuć, żeby HomeAI zapomniało — o fakt dotyczący jednej osoby
pytana jest ta osoba) i **nawyk, który HomeAI znalazło** (zatwierdź, żeby dodać go do planu, odrzuć, żeby nie był
proponowany znowu).

Na zrzucie Piotr (domownik) poprosił o 24 °C na termostacie; administratorka podniosła `climate.set_temperature` do
R3 w ustawieniu *Klasa ryzyka według akcji*, więc Anna musi to zatwierdzić.

### Rozmowa

![Rozmowa](docs/images/pl/04-chat.jpg)

Rozmawiasz z HomeAI na swoim koncie Home Assistanta (to także `conversation.homeai` dla Assist i satelitów głosowych
oraz karta rozmowy na pulpicie). Zapytaj, co się dzieje, dlaczego coś się stało, albo poproś, żeby coś zrobiło.
Każda akcja przechodzi przez politykę na Twoim koncie: gdy potrzebne jest Twoje potwierdzenie, HomeAI zada jedno
krótkie pytanie; gdy potrzebna jest czyjaś zgoda, powie o tym.

**„Powiedz mi, kiedy…”**: napisz *„Powiedz mi, kiedy zmywarka skończy”*, a HomeAI będzie tego pilnować i powie Ci
raz na telefonie (zobacz [Plan](#plan) → *Pilnuję dla ciebie*). Ustawienia decydują, kto może rozmawiać z HomeAI,
czy rozmowy mogą tylko czytać, działać, czy też zmieniać konfigurację, jak długie są odpowiedzi i czy osoby mówiące
przy jednym satelicie głosowym prowadzą wspólną rozmowę.

Bez poziomu AI rozmowa i tak odpowie podsumowaniem otwartych spraw.

### Plan

![Plan](docs/images/pl/05-plan.jpg)

Plan domu: akcje i przypomnienia, które HomeAI wykonuje o ustalonych porach.

- **Wkrótce**: najbliższe wystąpienia. **Pomiń** pomija jeden dzień. Wpisy publikowane przez inne integracje (tu
  program eco zmywarki) są pokazane ze źródłem; HomeAI nigdy ich nie wykonuje.
- **Wpisy**: każdy wpis z harmonogramem i autorem; edycja i usuwanie (domownicy mogą zmieniać swoje wpisy).
- **Pilnuję dla ciebie**: Twoje prośby „powiedz mi, kiedy…”, dopóki się nie spełnią albo nie wygasną.

**Dodaj do planu** otwiera formularz:

![Formularz wpisu planu](docs/images/pl/06-plan-form.jpg)

| Pole | Znaczenie |
|---|---|
| Rodzaj | *Akcja* (akcja Home Assistanta na encjach) albo *Przypomnienie* (wiadomość do ludzi) |
| Akcja, Encje, Dane | np. `light.turn_off` na `light.floor_lamp`; dane jako JSON, np. `{"brightness_pct": 30}` |
| Komu przypomnieć | kto jest w domu, inaczej wszystkim; kto jest w domu; wszystkim; administratorom |
| Kiedy | *Raz* (data i godzina), *Codziennie*, *W dni* (wybrane dni tygodnia), *Według słońca* (wschód, zachód, świt, zmierzch, południe słoneczne ± minuty, opcjonalnie dni) |
| Pomijaj, gdy nikogo nie ma | wpis nie działa, gdy nikogo nie ma w domu albo trwa tryb urlopu |

Wpis działa do klasy ryzyka, którą jego autor zatwierdził przy zapisie; domownicy mogą planować tylko proste akcje
komfortu i urządzeń. Pominięte wpisy wykonują się po restarcie (ustawienie *Nadrabiaj pominięte wpisy*). Ustawienia
decydują, kto może dodawać wpisy i jakie są domyślne wartości nowych.

### Obecność

![Obecność](docs/images/pl/07-presence.jpg)

Wyjazdy, goście, praca z domu i choroba – dla jednej osoby albo całego domu. Zmieniają to, jak HomeAI pilnuje domu
(wyjazd całego domu liczy się jak urlop: sprawy ochrony mają wyższą wagę, wpisy planu z opcją *pomijaj, gdy nikogo
nie ma* czekają) i kogo powiadamia. Są też publikowane jako `calendar.homeai_presence`, więc ogrzewanie albo
dowolna automatyzacja może z nich korzystać przez wyzwalacz kalendarza. Możesz je tworzyć w dowolnym kalendarzu:
tytuł wybiera rodzaj („Urlop Anna”, „Goście”).

### Uczenie i pamięć

- **Nawyki**, które HomeAI zauważyło (np. światło w przedpokoju w dni robocze o 6:40), czekają w panelu **HomeAI**
  jako prośby; wpisami planu stają się dopiero po czyjejś zgodzie.
- **Pamięć** to lista zadań **Pamięć** (`todo.homeai_memory`, w *Listach zadań*): każda pozycja to coś, co HomeAI wie
  o domu. Dodaj pozycję, żeby powiedzieć HomeAI fakt, zmień ją, żeby go poprawić, usuń, żeby HomeAI zapomniało
  (odhaczenie pozycji niczego nie zmienia). Fakty możesz też mówić w rozmowie. Fakty, które HomeAI zauważyło samo,
  czekają w skrzynce, aż ktoś je zatwierdzi. Faktów o jednej osobie nie ma na liście, bo każdy użytkownik Home
  Assistanta widzi każdą listę; zostają prywatne dla tej osoby i administratorów.
- **Przegląd tygodniowy**: krótkie podsumowanie tygodnia jako powiadomienie w Home Assistancie i, jeśli chcesz, na
  telefonach administratorów (z AI pisze je P1). Sekcja *Uczenie* w opcjach ustala, kiedy.

### Reguły

Własne wykrywanie, bez kodu: **Ustawienia → Urządzenia oraz usługi → HomeAI → Dodaj regułę**. Reguła otwiera sprawę,
gdy jej encje spełniają warunek przez pewien czas. Każda reguła to wpis na stronie integracji: **⋮ → Ponownie
skonfiguruj** ją zmienia, **Usuń** ją usuwa, a przełącznik *Włączona* w regule ją wstrzymuje. Reguły działają od
razu, bez restartu HomeAI.

| Pole | Znaczenie |
|---|---|
| Nazwa, Włączona | jak nazywają się sprawy reguły; czy działa |
| Co obserwuje: Encje / Etykieta / Obszar / Domena | lista encji albo wszystko z etykietą, w obszarze albo z domeny (łącznie: wszystkie warunki naraz) |
| Kiedy działa: Warunek, Stan lub liczba | *ma stan* / *nie ma stanu*, *jest powyżej* / *poniżej* liczby, *jest niedostępna* |
| Przez co najmniej | ile minut warunek musi trwać (0 = od razu) |
| Aktywna | *zawsze*, *tylko w nocy*, *tylko gdy nikogo nie ma*, *tylko gdy ktoś jest w domu* |
| Encje | *każda encja osobno* otwiera sygnał dla każdej encji; *tylko gdy spełniają wszystkie* raz dla wszystkich |
| Sprawa, którą otwiera: Waga, Kategoria, Kto jest potrzebny | jak poważna jest sprawa (0–4), jakiego rodzaju (bezpieczeństwo, ochrona, szkody, energia…), kto jest potrzebny |
| Porada | tekst, który widzą ludzie |

Przed zapisaniem ostatni krok pokazuje, ile encji obejmuje reguła i które z nich spełniają ją w tej chwili.
Ustawienie *Własne reguły: obserwuj* (opcje → *Wykrywanie*) wyłącza wszystkie reguły naraz.

### Dziennik

To, co HomeAI zrobiło, i dlaczego, jest w **Aktywności** (dzienniku zdarzeń) Home Assistanta, przy urządzeniu
HomeAI: otwarcie i zamknięcie spraw, akcje i ich wyniki, naprawy, decyzje AI i arbitra, zgody, powiadomienia, zmiany
planu i ustawień. Odfiltruj Aktywność po urządzeniu HomeAI albo otwórz urządzenie i jego aktywność. Akcje działają
jako użytkownik `HomeAI`, więc zmiany stanów, które wywołały, też to pokazują; można je cofnąć (`homeai.undo`). HomeAI
prowadzi też własny dziennik dla kontekstu AI i diagnostyki, przez czas z ustawienia *Jak długo trzymać dziennik*;
w okresie obserwacji zapisuje w nim, co *by zrobiło*.

### Ustawienia

**Ustawienia → Urządzenia oraz usługi → HomeAI → Konfiguruj.** Menu wymienia sekcje (Ogólne, Model domu, Domownicy i
sen, Prywatność, Wykrywanie, Sprawy, Ocena, Powiadomienia, Polityka, Akcje, Samonaprawa, Huby i mostki, Plan,
Ogrzewanie, AI, Prompty AI, Uczenie); każda otwiera formularz z nazwą i opisem każdego ustawienia. Zaawansowane
ustawienia są w zwiniętej części *Zaawansowane* na dole; *Wykrywanie* jest podzielone na zwinięte części według tego,
co obserwuje (baterie, czujniki bezpieczeństwa, zabezpieczenia…). Ustawienia czytane tylko przy starcie (np. odstęp
cyklu albo panele) po zapisaniu przeładowują HomeAI.

- **Ustawienia dla miejsca**: wybierz piętro, obszar, urządzenie, encję albo osobę, a potem miejsce; formularz
  pokazuje tylko ustawienia, które mogą tam być inne. Wypełnione pole to własna wartość miejsca; puste dziedziczy
  z poziomu wyżej (encja → urządzenie → obszar → piętro → cały dom); wyczyszczenie pola usuwa własną wartość
  miejsca. Tu ustawia się role osób, cele powiadomień i godziny snu.
- **Cofnij ostatnią zmianę** pokazuje ostatnią zmianę (co, gdzie, stara → nowa wartość) i ją odwraca; kolejne
  cofnięcie sięga o jedną zmianę dalej.
- **Przywróć domyślne w sekcji** przywraca domyślne wartości całej sekcji (wartości dla miejsc zostają).
- Zmiany, które obniżają ochronę (wyłączenie wykrywania bezpieczeństwa, podniesienie autonomii, wysyłanie więcej do
  AI w chmurze), wymagają potwierdzenia.
- **Eksport i import**: usługi `homeai.export_settings` (zwraca ustawienia jako dane odpowiedzi) i
  `homeai.import_settings` przenoszą wszystkie ustawienia między domami; import najpierw sprawdza wszystko
  (wszystko albo nic). Ustawienia są też w diagnostyce integracji.

**Polityka** zawiera poziomy autonomii dla klas ryzyka, *macierz wykonawca × klasa* (osobny poziom dla własnych reguł
HomeAI, AI, napraw i planu), klasy ryzyka według akcji i etykiety oraz okres obserwacji. Wszystkie ustawienia są
w [docs/settings.md](docs/settings.md).

### AI

- **Poziomy** to wpisy integracji (**Dodaj poziom AI**, zob. [Dodanie AI](#dodanie-ai-opcjonalnie)); każdy pokazuje
  swój model na stronie integracji i zmienia się go przez *Ponownie skonfiguruj*.
- **Wydatki i budżety** to encje urządzenia HomeAI: `sensor.homeai_ai_cost_today` i `sensor.homeai_ai_cost_month`
  (z budżetem i dzisiejszą liczbą wywołań w atrybutach), `number.homeai_ai_budget_daily` i
  `number.homeai_ai_budget_monthly`. *Tryb budżetu* (opcje → *AI*) decyduje, czy wyczerpany budżet wstrzymuje
  wywołania, czy tylko ostrzega.
- **Prompty**: opcje → **Prompty AI** mają pole dla każdej misji (ocena, dochodzenie, rozmowa, arbiter,
  podsumowanie); puste oznacza wbudowany prompt. Zasada, że dane z domu nigdy nie są poleceniem, jest zawsze
  dodawana, a odpowiedzi strukturalne zachowują swoje schematy, więc własny prompt nie poszerzy tego, co AI może
  zrobić.
- **Co zostało wysłane**: *Pobierz diagnostykę* na stronie integracji zawiera wbudowane i Twoje prompty oraz, przy
  włączonym *Zapisuj zapytania AI* (opcje → *Prywatność*), ostatnie zapytanie do każdego poziomu.

## Karty na pulpit

Karty są dostępne bez dodawania zasobów:

| Karta | YAML |
|---|---|
| Otwarte sprawy z szybkimi reakcjami | `type: custom:homeai-situations-card` (opcje: `title`, `min_severity`, domyślnie 1) |
| Co plan zrobi najbliżej | `type: custom:homeai-plan-card` (opcje: `title`, `days` domyślnie 2, `limit` domyślnie 6) |
| Rozmowa z HomeAI | `type: custom:homeai-chat-card` (opcja: `title`) |

```yaml
type: sections
sections:
  - type: grid
    cards:
      - type: custom:homeai-situations-card
        min_severity: 2
      - type: custom:homeai-plan-card
        days: 3
      - type: custom:homeai-chat-card
        title: Zapytaj HomeAI
      - type: entities
        entities:
          - select.homeai_autonomy
          - switch.homeai_vacation
          - switch.homeai_notifications_paused
          - sensor.homeai_next_plan_change
```

## Motywy

Panel i karty nie mają własnych kolorów, czcionek, zaokrągleń, cieni ani odstępów. Wszystko bierze się z motywu
Home Assistanta, jasnego albo ciemnego, przez te same zmienne, które czytają karty samego Home Assistanta. Dom z
własnym wyglądem ustawia w swoim motywie zmienne `--homeai-*`; czego nie da się zmienić zmienną, zmieni `::part()`.

Domyślny wygląd idzie za Liquid Glass Apple, zbudowanym ze zmiennych Home Assistanta:

- **Szkło tylko na warstwie nawigacji.** Górny pasek, zakładki, przyciski, pole rozmowy i edytory (arkusze) to
  półprzezroczysty, rozmyty materiał nad treścią. Sama treść (karty, listy, tekst) zostaje pełna, jak karty Home
  Assistanta.
- **Jeden materiał na grupę.** Zakładki dzielą jedną pływającą kapsułę, sekcje ustawień też; wybrana jest wyróżniona
  (wypełniona kolorem akcentu). Przyciski to szklane kapsuły, główna akcja jest wyróżniona.
- **Głębia.** Górny pasek i zakładki zostają na wierzchu, a treść przewija się pod nimi, rozmyta. Szkło ma cienką
  krawędź, odblask i cienie Home Assistanta, a arkusze unoszą się wyżej niż pasek.
- **Kształty.** Kontrolki to kapsuły; pojemniki, w których leżą, mają bardziej zaokrąglone rogi.
- **Dostępność.** Przy *Ogranicz przezroczystość* materiał robi się pełny. Przy *Zwiększ kontrast* szkło jest pełne i
  ma wyraźne krawędzie. Przy *Ogranicz ruch* animacje naciśnięcia i najechania stają (`--ha-animation-duration-*` Home
  Assistanta). Przeglądarki bez `color-mix()` dostają pełne kolory motywu.

```yaml
# plik motywu (frontend: themes: !include_dir_merge_named themes); klucze motywu pisze się bez "--"
Mój dom:
  homeai-card-background: "rgba(255, 255, 255, 0.7)"
  homeai-card-border-radius: 24px
  homeai-accent-color: "#c4581c"
  homeai-font-family: Georgia, serif
  modes:
    dark:
      homeai-card-background: "rgba(28, 28, 28, 0.7)"
```

| Zmienna | Domyślnie (zmienna Home Assistanta) | Co zmienia |
|---|---|---|
| `--homeai-text-color` | `--primary-text-color` | tekst |
| `--homeai-secondary-text-color` | `--secondary-text-color` | tekst drugoplanowy, godziny |
| `--homeai-accent-color` | `--primary-color` | przyciski, aktywną zakładkę, pola wyboru |
| `--homeai-on-accent-color` | `--text-primary-color` | tekst na kolorze akcentu |
| `--homeai-background` | `--primary-background-color` | tło panelu |
| `--homeai-surface-color` | `--secondary-background-color` | spokojniejsze powierzchnie (wiadomości HomeAI w rozmowie) |
| `--homeai-divider-color` | `--divider-color` | linie między pozycjami |
| `--homeai-error-color` | `--error-color` | komunikaty o błędach |
| `--homeai-header-background` | `--app-header-background-color` jako szkło (72 %) | górny pasek panelu |
| `--homeai-header-text-color` | `--app-header-text-color` | jego tekst |
| `--homeai-severity-0-color`, `--homeai-severity-1-color`, `--homeai-severity-2-color`, `--homeai-severity-3-color`, `--homeai-severity-4-color` | `--secondary-text-color`, `--success-color`, `--info-color`, `--warning-color`, `--error-color` | znaczki wagi 0–4 |
| `--homeai-severity-text-color` | `--text-primary-color` | cyfry na znaczkach |
| `--homeai-card-background` | `--ha-card-background`, inaczej `--card-background-color` | karty |
| `--homeai-card-border-color` | `--ha-card-border-color`, inaczej `--divider-color` | ramkę karty |
| `--homeai-card-border-width` | `--ha-card-border-width`, inaczej `--ha-border-width-sm` | ramkę karty |
| `--homeai-card-border-radius` | `--ha-card-border-radius`, inaczej `--ha-border-radius-lg` | rogi karty |
| `--homeai-card-box-shadow` | `--ha-card-box-shadow`, inaczej brak | cień karty |
| `--homeai-card-padding` | `--ha-space-4` | wnętrze karty |
| `--homeai-card-spacing` | `--ha-space-3` | odstęp między kartami |
| `--homeai-button-border-radius` | `--ha-border-radius-pill` | przyciski |
| `--homeai-button-padding` | `--ha-space-2` `--ha-space-4` | przyciski |
| `--homeai-button-border-color` | `--homeai-glass-border-color` | przyciski |
| `--homeai-button-background` | `--homeai-text-color` w 5 % | szklane przyciski |
| `--homeai-button-hover-background` | `--homeai-accent-color` w 12 % | szklane przyciski pod kursorem |
| `--homeai-button-prominent-background` | `--homeai-accent-color` | główną akcję, otwartą zakładkę, wybraną sekcję |
| `--homeai-button-prominent-box-shadow` | `--ha-box-shadow-s` | główną akcję |
| `--homeai-glass-tint` | `--ha-card-background`, inaczej `--card-background-color` | kolor szkła |
| `--homeai-glass-background` | `--homeai-glass-tint` w 72 % | materiał szkła (zakładki, pole rozmowy, arkusze) |
| `--homeai-glass-filter` | `blur(--ha-space-5) saturate(1.8)` | co szkło robi z treścią pod sobą |
| `--homeai-glass-border-color` | `--homeai-text-color` w 12 % | krawędź szkła |
| `--homeai-glass-highlight-color` | `--homeai-text-color` w 6 % | odblask na górnej krawędzi szkła |
| `--homeai-glass-box-shadow` | `--ha-box-shadow-m` | cień szkła |
| `--homeai-segmented-border-radius` | `--ha-border-radius-3xl` | kapsułę zakładek i sekcji, pole rozmowy |
| `--homeai-sheet-border-radius` | `--ha-border-radius-3xl` | edytory (arkusze) |
| `--homeai-sheet-box-shadow` | `--ha-box-shadow-l` | edytory (arkusze) |
| `--homeai-motion-duration` | `--ha-animation-duration-fast` | animacje naciśnięcia i najechania |
| `--homeai-input-background` | `--input-fill-color` | pola |
| `--homeai-input-text-color` | `--input-ink-color` | pola |
| `--homeai-input-border-color` | `--input-outlined-idle-border-color` | pola |
| `--homeai-input-border-radius` | `--ha-border-radius-sm` | pola |
| `--homeai-input-padding` | `--ha-space-2` | pola |
| `--homeai-badge-border-radius` | `--ha-border-radius-pill` | znaczki wagi |
| `--homeai-message-border-radius` | `--ha-border-radius-xl` | wiadomości w rozmowie |
| `--homeai-user-message-background` | `--homeai-accent-color` | twoje wiadomości |
| `--homeai-user-message-text-color` | `--homeai-on-accent-color` | twoje wiadomości |
| `--homeai-assistant-message-background` | `--homeai-surface-color` | wiadomości HomeAI |
| `--homeai-assistant-message-text-color` | `--homeai-text-color` | wiadomości HomeAI |
| `--homeai-font-family` | `--ha-font-family-body` | cały tekst |
| `--homeai-code-font-family` | `--ha-font-family-code` | prompty i ustawienia JSON |
| `--homeai-font-size` | `--ha-font-size-m` | tekst |
| `--homeai-secondary-font-size` | `--ha-font-size-s` | tekst drugoplanowy, znaczki |
| `--homeai-title-font-size` | `--ha-font-size-l` | tytuły kart, nagłówki |
| `--homeai-title-font-weight` | `--ha-font-weight-medium` | tytuły kart, nagłówki |
| `--homeai-header-font-size` | `--ha-font-size-xl` | tytuł panelu |
| `--homeai-header-font-weight` | `--ha-font-weight-normal` | tytuł panelu |
| `--homeai-spacing` | `--ha-space-2` | podstawowy krok (odstępy, wiersze list); mniejsze i większe idą za nim |
| `--homeai-content-padding` | `--ha-content-gutter` | margines treści panelu |
| `--homeai-content-max-width` | 68em | szerokość treści panelu |
| `--homeai-header-height` | `--header-height` | górny pasek panelu |
| `--homeai-reading-width` | 48em | szerokość widoków, które są jedną kolumną tekstu (sprawy, obecność, rozmowa) |
| `--homeai-section-spacing` | `--ha-space-6` | między sekcjami |
| `--homeai-row-padding-x`, `--homeai-row-padding-y` | `--ha-space-4`, `--ha-space-3` | wnętrze wiersza listy |
| `--homeai-row-hover-background` | `--homeai-text-color` w 4 % | wiersz listy pod kursorem |
| `--homeai-dot-size` | 0.625em | kropka wagi na początku wiersza |
| `--homeai-scrim-color` | `--primary-text-color` w 32 % | tło za otwartym arkuszem |

Części do `::part()` ze strony, na której jest element (card-mod, moduł frontendu z własnym CSS; same pliki motywów
Home Assistanta ustawiają tylko zmienne). Każdy panel HomeAI to ten sam element, `homeai-panel`, i przekazuje dalej
części swoich widoków, więc `homeai-panel::part(card)` sięga kart i list w każdym panelu i zakładce:

| Część | Co |
|---|---|
| `card`, `title`, `heading` | karta, jej tytuł, nagłówek między kartami |
| `badge`, `badge-0`, `badge-1`, `badge-2`, `badge-3`, `badge-4` | kropka albo znaczek wagi (i ten dla danej wagi) |
| `button`, `button-primary`, `button-quiet` | każdy przycisk, przycisk główny (także wybrana opcja albo dzień tygodnia), cichy (anuluj, usuń, pokaż więcej) |
| `segmented`, `sheet`, `composer` | wybór jednej z opcji w kapsule (co ma się stać, kiedy), edytor (arkusz), pole rozmowy |
| `input` | pola, listy wyboru, pola wyboru |
| `list`, `row`, `row-title`, `row-meta`, `time`, `day` | lista, wiersz, jego tytuł, linia szczegółów i godzina, nagłówek dnia w planie |
| `pager` | strony pod długą listą (poprzednie, gdzie jesteś, następne) |
| `empty`, `error` | napis „nic tu nie ma”, błąd |
| `log`, `message`, `message-user`, `message-assistant` | rozmowa: przebieg i wiadomości |
| `header`, `header-title`, `tabs`, `tab`, `tab-active`, `tab-icon`, `tab-label`, `content` | tylko panel: górny pasek, tytuł, zakładki (ikona zakładki pokazuje się na telefonie, gdy jest ich dużo), treść |

```css
homeai-panel::part(sheet) { backdrop-filter: blur(32px) saturate(2); }
homeai-panel::part(tab-active) { font-weight: 700; }
homeai-situations-card::part(card) { border-width: 0; }
```

## Na telefonie

<p>
  <img src="docs/images/pl/19-phone-dashboard.jpg" alt="Pulpit na telefonie" width="300">
  <img src="docs/images/pl/20-phone-situations.jpg" alt="Sprawy na telefonie" width="300">
</p>

- Powiadomienia trafiają do aplikacji Companion każdej osoby (znajdowanej automatycznie; dodatkowe cele dla osoby
  w opcjach: *Ustawienia dla miejsca → Osoba → Powiadomienia*). Mają przyciski **Wiem**, **Zajmę się** i **Wycisz**; prośby o zgodę mają **Zgoda**
  i **Odmowa**.
- Kto dostaje co, zależy od wagi: krytyczne (tylko bezpieczeństwo) trafiają od razu do wszystkich alertem
  krytycznym i powtarzają się co 5 minut (mogą budzić), wysokie do
  osób w domu (inaczej do wszystkich) i po 15 minutach do wszystkich, średnie do osób w domu (inaczej do wszystkich),
  niskie tylko do panelu i podsumowania. Każda drabina to ustawienie.
- Śpiący dostają tylko powiadomienia krytyczne. Dzienne limity, przełącznik pauzy i podsumowanie dbają o spokój.
- Wszystko, co zostało załatwione (potwierdzone, przejęte, rozwiązane), znika z telefonów.

## Kalendarze

![Kalendarze](docs/images/pl/18-calendar.jpg)

`calendar.homeai_plan` pokazuje plan (dodanie wydarzenia tworzy przypomnienie, usunięcie wystąpienia je pomija) i to,
co planują inne integracje. `calendar.homeai_presence` pokazuje wyjątki obecności. Oba działają z wyzwalaczami
kalendarza.

## Ogrzewanie

HomeAI współpracuje z każdym termostatem, który mówi jego **kontraktem harmonogramu** (atrybut `homeai_schedule` na
encji `climate`, zob. [docs/integrations.md](docs/integrations.md#thermostat-schedule-contract), po angielsku), np. z
Heat Zones. Termostat ma własny harmonogram tygodniowy; HomeAI nigdy nie ma własnego planu ogrzewania.

- **Zwykłe sterowanie bez zmian.** „Zrób cieplej w salonie” ustawia temperaturę jak na każdym urządzeniu (R2), a
  termostat trzyma ją do następnego bloku.
- **Nadpisania na czas, przez samo HomeAI.** Z `calendar.homeai_presence` i obecności:

  | Kiedy | Gdzie | Preset (ustawienie) |
  |---|---|---|
  | cały dom wyjeżdża (wyjazd domu albo wyjazdy wszystkich domowników naraz), tryb urlopu | wszędzie | `away` |
  | goście | części wspólne | `comfort` |
  | praca z domu | miejsce pracy osoby | `comfort` |
  | choroba | wszędzie | `comfort` |
  | nikogo w domu od godziny (ustawienie) | wszędzie, aż ktoś wróci | `eco` albo harmonogram, gdy ma chłodniej |
  | ktoś aktywny w pokoju (encja z etykietą *HomeAI: activity*, np. moc przy biurku powyżej 20 W) | ten pokój | `comfort` albo niższy limit zaworu |

  Każde nadpisanie trafia do termostatu ze `source: homeai` i powodem, przez politykę jako działanie na urządzeniu
  (R2) osobnego aktora, *Nadpisania ogrzewania*: HomeAI ustawia je samo (ustawienie *Nadpisania ogrzewania:
  urządzenia (R2)*, domyślnie *Działaj*), bo kończą się same, a zmiana człowieka na termostacie wygrywa. W okresie
  obserwacji HomeAI tylko je zapisuje; dom, który chce zatwierdzać każde nadpisanie, ustawia ten poziom na
  *Zaproponuj i zapytaj*. Wydarzenia z kalendarza idą kilka godzin wcześniej, żeby pokój zdążył się nagrzać.
  Gdy powód znika (wyjazd odwołany, ktoś wrócił), HomeAI zdejmuje swoje nadpisanie; gdy zdejmie je człowiek na
  termostacie, HomeAI nie ustawi go ponownie z tego powodu.
- **Zmiany harmonogramu tylko jako propozycje.** Gdy ludzie stale grzeją ręcznie przed blokiem (albo wcześniej
  kładą się spać) w większość dni roboczych albo weekendowych, HomeAI proponuje przesunąć ten blok. Nowy tydzień to
  konfiguracja (R4): czeka w *Zgodach* na administratora.
- **Role pokoi.** Goście ogrzewają części wspólne, a praca z domu miejsce pracy osoby. Pokoje dostają role (sypialnia,
  łazienka, część wspólna, miejsce pracy) z ustawienia *Rola pokoju* dla pokoju, z etykiet *HomeAI: bedroom*,
  *HomeAI: bathroom*, *HomeAI: common space* i *HomeAI: workplace* (na pokoju albo na urządzeniu w nim), albo z ikony
  i nazwy pokoju. Miejsce pracy osoby to ustawienie *Miejsce pracy* tej osoby (sekcja *Domownicy i sen*).

Wszystkie presety i czasy są w opcjach (*Konfiguruj → Ogrzewanie*), presety także dla pomieszczenia albo termostatu
(*Ustawienia dla miejsca*).

## Encje

| Encja | Do czego |
|---|---|
| `sensor.homeai_situations` | Liczba otwartych spraw wymagających uwagi; atrybut `situations` z listą (tytuł, rodzaj, waga, kategoria, do pięciu encji, obszar…) |
| `binary_sensor.homeai_attention_needed` | Włączony, gdy coś o wadze 2+ nie zostało potwierdzone |
| `event.homeai_situation`, `event.homeai_notification` | Zdarzenia cyklu życia spraw i powiadomień dla automatyzacji i wyświetlaczy |
| `calendar.homeai_plan`, `calendar.homeai_presence` | Plan i wyjątki obecności |
| `select.homeai_autonomy` | Jeden suwak nad całą polityką: tylko obserwuj, ostrożnie, zrównoważenie, śmiało (tylko administratorzy) |
| `switch.homeai_ai`, `switch.homeai_vacation`, `switch.homeai_notifications_paused` | AI włączone/wyłączone, tryb urlopu, pauza powiadomień (krytyczne domyślnie nadal wychodzą) |
| `number.homeai_ai_budget_daily`, `number.homeai_ai_budget_monthly` | Budżety AI na dzień i na miesiąc |
| `todo.homeai_memory` | Co HomeAI pamięta: dodawaj, zmieniaj i usuwaj fakty |
| `sensor.homeai_next_plan_change` | Kiedy i co plan zrobi najbliżej |
| `sensor.homeai_ai_cost_today`, `sensor.homeai_ai_cost_month` | Szacowane koszty AI; atrybuty: budżet i dzisiejsze wywołania |
| `conversation.homeai` | Rozmowa z HomeAI z Assist i satelitów głosowych |

## Usługi i automatyzacje

| Usługa | Co robi |
|---|---|
| `homeai.ask` | Pyta HomeAI na koncie wywołującego; zwraca odpowiedź (`reply`, `actions`) |
| `homeai.watch` | „Powiedz mi, kiedy”: `entity_id`, `condition` (state, not_state, above, below, changes), `value`, `message`, `hours` |
| `homeai.report_signal` / `homeai.clear_signal` | Zgłasza albo kasuje własny sygnał (niżej) |
| `homeai.acknowledge` / `handle` / `snooze` / `dismiss` | Reakcja na sprawę po `situation_id`; wszystkie poza `dismiss` przyjmują też `all: true` dla każdej otwartej |
| `homeai.approve` / `deny` | Decyzja w sprawie prośby o zgodę |
| `homeai.undo` | Cofa akcję wykonaną przez HomeAI |
| `homeai.plan_add` / `plan_remove` / `plan_skip` | Edycja planu |
| `homeai.presence_add` / `presence_remove` | Edycja wyjątków obecności |
| `homeai.send_digest` | Wysyła podsumowanie teraz |
| `homeai.run_mission` | Uruchamia misję teraz (ocena, dochodzenie, arbitraż, podsumowanie, przegląd tygodniowy, uczenie); tylko administratorzy i automatyzacje |
| `homeai.export_settings` / `import_settings` | Eksportuje ustawienia (dane odpowiedzi) albo zastępuje je eksportem; tylko administratorzy i automatyzacje |

Przykłady:

```yaml
# Zapytaj HomeAI i przeczytaj odpowiedź na głos
- action: homeai.ask
  data:
    text: "Czy w domu jest coś otwartego?"
  response_variable: answer
- action: tts.speak
  target:
    entity_id: tts.piper
  data:
    media_player_entity_id: media_player.kuchnia
    message: "{{ answer.reply }}"

# Powiedz mi, kiedy pralka skończy
- action: homeai.watch
  data:
    entity_id: sensor.pralka_stan
    condition: state
    value: idle
    message: "Pranie skończone."

# Przypomnienie w każdą sobotę o 10:00 dla tych, którzy są w domu
- action: homeai.plan_add
  data:
    reminder: "Podlej rośliny"
    kind: weekly
    days: [5]
    time: "10:00"
    to: home

# Własny sygnał z automatyzacji
- action: homeai.report_signal
  data:
    id: garaz_otwarty
    title: "Garaż jest otwarty od 30 minut"
    severity: 2
    category: security
    need: member
```

Blueprinty w [`blueprints/automation/homeai/`](blueprints/automation/homeai/) pokazują powiadomienia HomeAI na zegarze
AWTRIX albo na dowolnej encji powiadomień (telewizor, tablet, wyświetlacz).

## Co HomeAI może zrobić samo

| Klasa | Przykłady | HomeAI samo (domyślnie) | Na prośbę osoby |
|---|---|---|---|
| R0 odczyt | stany, historia, logi | tak | tak |
| R1 komfort | światła, sceny, wentylatory, media, wiadomości | działa i informuje (po okresie obserwacji) | tak |
| R2 urządzenia | przełączniki, rolety, temperatura i nadpisania ogrzewania, odkurzacz | proponuje i pyta; własne nadpisania ogrzewania HomeAI robi sam | tak albo z potwierdzeniem (ustawienie) |
| R3 system | przeładowanie integracji, restart dodatku lub mostka, ponowienie kopii | tylko ze scenariuszy napraw, w dziennym limicie (po okresie obserwacji) | administratorzy |
| R4 konfiguracja | automatyzacje, skrypty, sceny, pomocnicy, pulpity, harmonogram tygodniowy termostatu | proponuje; zatwierdza administrator | administratorzy, z potwierdzeniem |
| R5 ochrona | zamki, alarmy, bramy i drzwi garażowe, kamery | nigdy, poza akcjami ochronnymi | z potwierdzeniem |
| R6 nieodwracalne | usuwanie konfiguracji, restart Home Assistanta | nigdy | administratorzy, z potwierdzeniem |

- **Suwak autonomii** (`select.homeai_autonomy`) przesuwa wszystkie poziomy naraz: *tylko obserwuj*, *ostrożnie*,
  *zrównoważenie* (domyślnie), *śmiało*.
- **Macierz wykonawca × klasa** daje własnym regułom HomeAI, AI, naprawom albo planowi osobny poziom dla każdej klasy.
- **Klasy ryzyka** można zmienić dla akcji albo domeny, dla etykiety oraz dla encji, urządzenia, pomieszczenia albo
  piętra.
- **Akcje ochronne** (zamknięcie zaworu wody przy zalaniu, wyłączenie grzania przy dymie…) działają od razu, ale tylko
  na encjach z etykietą *HomeAI: protective action*.
- AI nigdy nie działa poza polityką: każde wywołanie narzędzia przechodzi te same sprawdzenia co osoba na swoim koncie.

Szczegóły: [docs/policy.md](docs/policy.md) (po angielsku).

## Etykiety

HomeAI tworzy te etykiety; nadaj je encjom albo urządzeniom w Home Assistancie:

| Etykieta | Działanie |
|---|---|
| **HomeAI: ignore** | HomeAI tego nie pilnuje i nie dotyka |
| **HomeAI: critical** | Problemy z tym są zawsze pilne, a krytyczne, gdy dotyczą bezpieczeństwa (np. gniazdko zamrażarki, pompa w studzience, czujnik dymu) |
| **HomeAI: protective action** | Przy alarmie bezpieczeństwa HomeAI może od razu przełączyć to w bezpieczny stan (zawory, grzałki) |
| **HomeAI: personal** | Urządzenie osobiste (telefon, laptop): nie jest zgłaszane, gdy znika z sieci |
| **HomeAI: private** | Nigdy nie trafia do AI w chmurze |
| **HomeAI: bedroom**, **bathroom**, **common space**, **workplace** | Rola pokoju, na którym jest (albo pokoju urządzenia, na którym jest), dla ogrzewania |
| **HomeAI: activity** | Gdy jest aktywna (moc przy biurku, komputer), ktoś jest zajęty w jej pokoju: ogrzewanie pokoju reaguje |

## Prywatność

Wszystko, co HomeAI przechowuje, zostaje w Home Assistancie. Dane opuszczają dom tylko wtedy, gdy dodasz poziom AI w
chmurze, i tylko w zakresie poziomu prywatności:

| Poziom | Co dostaje model w chmurze |
|---|---|
| Minimalny | Osoby jako „Osoba A”, pomieszczenia jako „Pomieszczenie A”, urządzenia jako „Urządzenie A”; bez tytułów spraw, dziennika i tytułów z kalendarza |
| Standardowy (domyślnie) | Nazwy urządzeń, pomieszczeń i osób; nigdy wykluczone encje ani encje z *HomeAI: private*, nigdy sekrety |
| Pełny | Standardowy plus tytuły wydarzeń z kalendarzy |

Klucze API, tokeny, hasła i adresy kamer nigdy nie są wysyłane. Szczegóły: [docs/privacy.md](docs/privacy.md)
(po angielsku).

## Dla innych integracji

- **Zgłaszanie sygnałów**: usługa `homeai.report_signal` albo atrybut encji `homeai_signals` z listą
  `{id, title, severity, category?, description?, need?, group?}`.
- **Publikowanie planów**: atrybut encji `homeai_plan` z listą `{start, title, end?}`; HomeAI pokazuje je w swoim
  planie i kalendarzu i nigdy ich nie wykonuje.
- **Kontrakt harmonogramu termostatu**: encja `climate` z `homeai_schedule: {version: 1, domain}` i usługami
  `add_override`, `remove_override`, `get_schedule`, `set_schedule` i `estimate`; HomeAI ustawia nadpisania z
  obecności i proponuje zmiany harmonogramu.
- **Zdarzenia**: `homeai_situation`, `homeai_notification`, `homeai_action`, `homeai_approval`.
- **LLM API „HomeAI”**: inni asystenci mogą czytać sprawy i działać przez politykę HomeAI.

Szczegóły: [docs/integrations.md](docs/integrations.md) (po angielsku).

## Problemy i pytania

**Zaraz po instalacji nic się nie pojawia.** HomeAI czeka kilka minut po starcie, żeby integracje zdążyły wstać
(ustawienie *Spokój po starcie*), a nowa sprawa czeka minimalny czas zależny od kategorii (bezpieczeństwo bez
czekania).

**HomeAI nic nie robi samo.** Trwa okres obserwacji (domyślnie 14 dni): dziennik pokazuje, co by zrobiło. Skróć
*Okres obserwacji* w opcjach (*Konfiguruj → Polityka*) albo przesuń suwak autonomii.

**Nikt nie dostaje powiadomień.** Zainstaluj aplikację Companion i zaloguj się na konto każdej osoby; sprawdź
opcje (*Ustawienia dla miejsca → Osoba*, sekcja *Powiadomienia*: cele, *Wykrywaj telefony*) i czy powiadomienia nie
są wstrzymane.
Niska waga trafia tylko do panelu i podsumowania.

**Fałszywy alarm.** Naciśnij **To nie problem**, nadaj encji etykietę *HomeAI: ignore*, zmień próg dla tej encji
albo pomieszczenia w opcjach (*Ustawienia dla miejsca*) albo wyłącz dla niej dane wykrywanie. Czujniki wewnątrz urządzeń
(zamrażarka, lodówka, piekarnik, akwarium) są rozpoznawane po nazwie i nie są traktowane jak temperatura
pomieszczenia (ustawienie *Czujniki w urządzeniach*).

**Ile kosztuje AI?** Modele lokalne nic nie kosztują. Koszt w chmurze zależy od modelu i tego, ile dzieje się w domu:
każde wywołanie jest wyceniane i liczone, czujniki kosztów AI pokazują wydatki, a budżety dzienny i miesięczny wstrzymują
wywołania po ich osiągnięciu (albo tylko ostrzegają, jeśli tak wybierzesz).

**Czy HomeAI może zepsuć mi konfigurację?** Zmiany konfiguracji (R4) są tylko proponowane i wymagają zgody
administratora; akcje nieodwracalne (R6) nigdy nie są autonomiczne; każda akcja autonomiczna jest zapisywana i można
ją cofnąć.

**Gdzie są logi?** Aktywność Home Assistanta (dziennik HomeAI i akcje użytkownika `HomeAI`), *Ustawienia → System →
Logi* (`custom_components.homeai`) i *Pobierz diagnostykę* na stronie integracji (dziennik, ustawienia i prompty;
klucze i tokeny ukryte).

**Gdzie jest panel Zarządzanie HomeAI?** Od 1.7 jego części są w Home Assistancie: ustawienia w **Konfiguruj**,
reguły jako wpisy **Dodaj regułę**, uczenie i pamięć w skrzynce i liście zadań **Pamięć**, dziennik w **Aktywności**,
AI jako encje, *Prompty AI* i diagnostyka. Stare linki do `/homeai-manage` otwierają stronę integracji (albo
Aktywność dla dziennika). Reguły sprzed 1.7 zostały przeniesione do wpisów reguł przy pierwszym starcie.

## Dokumentacja

Szczegółowa dokumentacja jest po angielsku:

- [Architektura](docs/architecture.md): jak sygnały stają się sprawami, decyzjami i akcjami.
- [Polityka ryzyka](docs/policy.md): klasy, poziomy autonomii, zgody, akcje ochronne.
- [Poziomy AI](docs/ai.md): dostawcy, budżety, rozmowy, prompty, arbiter, ewaluacje.
- [Prywatność](docs/privacy.md): co opuszcza dom na każdym poziomie.
- [Integracja z HomeAI](docs/integrations.md): sygnały, plany, zdarzenia, kalendarze, blueprinty.
- [Wszystkie ustawienia](docs/settings.md): generowane z rejestru ustawień.
- [Lista zmian](CHANGELOG.md).

## Rozwój i licencja

Zobacz [CONTRIBUTING.md](CONTRIBUTING.md). Zgłoszenia bezpieczeństwa: [SECURITY.md](SECURITY.md). Licencja:
[Apache-2.0](LICENSE).
