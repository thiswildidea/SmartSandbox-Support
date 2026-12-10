# SmartSandbox
Uživatelská příručka SmartSandbox · Obsah se automaticky přepíná podle jazyka rozhraní

*[English](help-en-US.md) · [Čeština](help-cs.md) · [Deutsch](help-de.md) · [Español](help-es.md) · [Français](help-fr.md) · [Italiano](help-it.md) · [日本語](help-ja.md) · [한국어](help-ko.md) · [Polski](help-pl.md) · [Português (Brasil)](help-pt-BR.md) · [Русский](help-ru.md) · [Türkçe](help-tr.md) · [简体中文](help-zh-Hans.md) · [繁體中文](help-zh-Hant.md)*


## rychlý start
- Plot objekt
  - Vyberte šipku, trasu, oblast, text nebo značku na panelu nástrojů a poté klikněte na mapu podle výzvy k dokončení kreslení.
- Přepnout zobrazení
  - Použijte "Zobrazit" pro přepínání mezi 2D / 3D / rozdělenou obrazovkou; ve 3D můžete upravit terén, osvětlení a počasí.
- Řezací pískový stůl
  - Otevřete „Physical Sandbox“, rozdělte aktuální rozsah mapy na částečnou 3D scénu a upravte faktor přehánění a základní styl.
- Přehrát odpočet
  - Nastavte periodu objektu a klíčové snímky objektivu na časové ose, klikněte na tlačítko přehrávání nebo stiskněte mezerník pro zahájení odpočtu.

![Přehled rozhraní](media/overview.png)


## Přehled rozhraní
Okno je shora dolů rozděleno na pět částí. Jejich znalost vám může pomoci rychleji dokončit vykreslování a dedukce.
- Záhlaví: Ikona aplikace, Předchozí/Domovská stránka/Další stránka, Nastavení, Nápověda a tlačítko aktualizace, které se zobrazí pouze v případě, že je k dispozici nová verze.
- Panel nástrojů: Soubor, Zpět a Opakovat, Nástroje kreslení, Časová osa, Prezentace, Umístění, Pískoviště a Prostředí.
- Pracovní plocha mapy: 2D mapa nahoře a 3D scéna dole. Pomocí „Zobrazit“ můžete přepnout na jednu nebo rozdělenou obrazovku.
- Pravý panel vlastností a časová osa: Upravte vlastnosti po výběru objektu; časová osa řídí dobu vzhledu objektu a klíčové snímky objektivu.

## Rychlý přehled panelu nástrojů
Obrázek níže ukazuje panel nástrojů v horní části aplikace. Tabulka představuje každou ikonu v pořadí zleva doprava; pro nástroje kreslení klikněte na mapu podle výzvy k výběru bodu, stiskněte Esc pro zrušení a stiskněte Enter pro ukončení.

![Rychlý přehled panelu nástrojů](media/toolbar.png)

### Soubory a data
- Soubor
  - Nový, otevřít, uložit, importovat a exportovat
- Uložit / Vrátit zpět / Znovu
  - Uložit aktuální karanténu; vrátit zpět nebo obnovit předchozí operaci (Ctrl+S / Ctrl+Z / Ctrl+Y).

### nástroje pro kreslení
- Vyberte
  - Vyberte a přesuňte objekt; stiskněte Delete pro odstranění vybraného objektu.
- šipka
  - Klikněte nejprve na konec šipky a poté na konec šipky, který je vhodný pro označení směru jednosměrné akce.
  - Kliknutím na více než 3 kontrolní body za sebou nakreslíte zakřivenou cestu.
- rybina / kleště
  - Pomocí více kontrolních bodů nakreslete speciální šipky k vyjádření taktických významů, jako je obklíčení a obklíčení.
- trasa
  - Kliknutím na více bodů za sebou vytvoříte křivku vhodnou pro znázornění cest a zásobovacích čar.
- oblast
  - Kliknutím na více než 3 vrcholy vytvoříte obličej, který se používá k označení oblasti odpovědnosti, rozsahu nebo oblasti situace.
- text
  - Klepnutím umístěte štítek na mapu a obsah a styl textu lze upravit na pravém panelu.
- značka
  - Klepnutím umístěte značku tečky a změňte styl ikony z knihovny symbolů.
- GPX trať
  - Importujte soubory GPX a překryjte externě shromážděné trajektorie na mapu.

### Časová osa a dedukce
- časová osa
  - Zobrazit nebo skrýt časovou osu odpočtu a nastavit období objektů a klíčové snímky snímku.
- Prezentace
  - Přehrajte si odpočet na celou obrazovku, vhodný pro reportování a prezentaci.

### Pohledy a scény
- Polohování
  - Nabídka určování polohy nabízí tři způsoby: získání polohy zařízení, zadání souřadnic zeměpisné šířky a délky a vyhledávání podle názvu místa (bezplatná služba, není vyžadován žádný klíč API).
- pískový stůl
  - Otevřete „Physical Sandbox“, rozdělte aktuální rozsah mapy na částečnou 3D scénu a upravte faktor přehánění a základní styl.
- Prostředí
  - Upravte osvětlení, stíny a počasí ve 3D scénách.
- základní mapa
  - Přepínejte mezi terénem, snímky, ulicemi, tmavými nebo vlastními podkladovými mapami.
- režim zobrazení
  - Použijte "Zobrazit" pro přepínání mezi 2D / 3D / rozdělenou obrazovkou; ve 3D můžete upravit terén, osvětlení a počasí.

![nástroje pro kreslení](media/draw.png)


## Tři způsoby polohování
- Umístění zařízení
  - Zjistěte aktuální polohu a proskočte službou určování polohy systému. Při prvním použití musíte autorizovat oprávnění k umístění.
- Umístění souřadnic
  - Zadejte zeměpisnou šířku a délku pro skok k cíli nebo přepněte do režimu umístění značky a vytvořte značku na zadaných souřadnicích.
- Umístění názvu místa
  - Zadejte název místa pro hledání a skok; vyhledávání podle názvu místa závisí na službách ArcGIS a vyžaduje dostupné síťové připojení.

![Tři způsoby polohování](media/locate.png)


## Pohledy a scény
Stisknutím klávesy V můžete procházet 2D mapami, 3D scénami a pohledy na rozdělené obrazovce; při rozdělené obrazovce zůstávají dosahy kamery na obou stranách synchronizované.
- 2D mapa
- 3D scéna
- Zobrazení rozdělené obrazovky
3D scéna podporuje reliéf terénu, obrázky a základní mapy ulic; rozteč a orientaci kamery lze upravit v oblasti zobrazení polohy na panelu nástrojů.

## Fyzický pískový stůl
Pískový stůl rozdělí aktuální rozsah 2D mapy na částečnou 3D scénu, což usnadňuje pozorování prostorového vztahu mezi terénem a vykreslováním.
- Switch: Po zapnutí se sandbox vygeneruje podle aktuálního rozsahu mapy; změnou rozsahu jej můžete znovu oříznout. Zvětšení terénu: Zesiluje výškové rozdíly 1 až 5krát.
- Základna: Lze zobrazit boční stěny a vybrat barvu; barva pozadí se používá k ohraničení pozemku. Po nastavení se na stavovém řádku zobrazí výška středu pískového stolu pro snadné ověření.
- Poznámka: Přepnutím sandboxu se znovu vytvoří 3D scéna a může být nutné znovu nastavit fotoaparát.

![Fyzický pískový stůl](media/table.png)


## prostředí a počasí
- Osvětlení: Nastavte datum a čas a poloha slunce se mění s datem a hodinou; můžete zapnout stíny a upravit intenzitu a nastavit animace časového období.
- Počasí: pět efektů: slunečno, zataženo, déšť, sníh, mlha, nastavitelná intenzita. Globální 3D scéna využívá přirozené počasí; fyzický sandbox je simulován překrytím obrazovky.
- Počasí a osvětlení ovlivňují pouze krajinu scény a nemění data vykreslování ani zeměpisnou polohu.

## Časová osa a dedukce
- Období objektu: Po výběru objektu nastavte čas začátku a konce. Během přehrávání se objekt zobrazí nebo skryje podle nastavené doby.
- Klíčové snímky objektivu: Zaznamenejte polohu, rozteč a orientaci objektivu v konkrétním okamžiku a během přehrávání automaticky plynule přecházejte mezi klíčovými snímky.
- Chcete-li přehrát/pozastavit, stiskněte mezerník; tlačítko stop se vrátí do výchozího bodu; "Demonstrace" se přehrává v režimu celé obrazovky, vhodné pro prezentace.

![Časová osa a dedukce](media/timeline.png)


## Soubory a data
- Vytvořte nový, abyste vyčistili aktuální karanténu; otevřít a načíst uložený projekt; uložit (Ctrl+S), chcete-li zapsat vykreslovací objekty, karanténu a nastavení prostředí do místního souboru.
- Podporuje import souborů trajektorie GPX; data jsou uložena lokálně a nebudou automaticky nahrána na server.

## Vyžaduje se předplatné
Měsíční předplatné SmartSandbox zahrnuje ukládání a otevírání sandboxů, tiskové sestavy a nahrávání videa. Předplaťte si a můžete tuto funkci dál používat.
- Bez předplatného nelze vodoznak vypnout a zůstává v plné síle. Předplaťte si, abyste jej vypnuli nebo zeslabili.
- Microsoft Store je nyní nedostupný (vývojová verze nebo dosud nepublikováno). Nainstalujte verzi z obchodu a zkuste to znovu.
- Předplatné aktivováno
- Předplatné nebylo dokončeno. Zkuste to později.

## Nastavení a personalizace
Kliknutím na ozubené kolo v záhlaví vstoupíte do nastavení: můžete přepínat jazyk a téma rozhraní, konfigurovat vodoznaky, nastavovat spouštěcí ikony a ikony na hlavním panelu a zobrazovat diagnostické informace.
Přepínání jazyků a témat se projeví okamžitě; text rozhraní (včetně této stránky) se změní podle zvoleného jazyka.

![Nastavení a personalizace](media/settings.png)


## Klávesové zkratky
- Ctrl + Z
  - Vraťte zpět předchozí akci
- Ctrl + Y
  - Opakujte nedokončenou akci
- Ctrl + S
  - Uložit aktuální projekt
- Delete
  - Smazat vybrané objekty
- R
  - Opačný směr šipky
- Enter
  - Ukončit aktuální kreslení
- Esc
  - Zrušit kreslení nebo výběr
- Space
  - Přehrát/pozastavit odpočet
- V
  - Procházejte pohledy

## FAQ

### Mapy se poprvé načítají pomalu?
Při prvním spuštění je normální stáhnout podkladovou mapu a data terénu; poté se výrazně zrychlí.

### Nelze zobrazit vyhledávání podle názvu místa nebo základní mapu?
Zkontrolujte prosím připojení k síti; vyhledávání podle základní mapy i podle názvu místa využívá bezplatné služby ve veřejné síti a nevyžadují konfiguraci klíče API.

### Nevidíte změnu po úpravě s nadsázkou terénu?
Potvrďte, že je pískový stůl zapnutý; nadsázka působí na výškové dlaždice a změna plochých ploch není patrná. Pro ověření lze použít hodnotu nadmořské výšky ve stavovém řádku.

### Efekt počasí v pískovišti není zřejmý?
Pískový stůl je místní scéna, původní počasí není k dispozici a obrázky počasí jsou simulovány překrývajícím se způsobem; můžete zkusit zvýšit intenzitu.

### Proč není v záhlaví žádné tlačítko aktualizace?
Zobrazí se pouze v případě, že obchod s aplikacemi zjistí novou verzi; tlačítko bude skryto, pokud je již k dispozici nejnovější verze.

![pomoc](media/help.png)


---
[Support home](../index.md) · [隐私政策](../privacy.md)
