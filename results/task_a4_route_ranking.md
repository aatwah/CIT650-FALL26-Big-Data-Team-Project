# Task A4: Route Ranking Summary

- **Source:** `hdfs://namenode:8020/citibike/clean`
- **HDFS Output (Top 20 Routes):** `hdfs://namenode:8020/citibike/results/task_a4_top20_routes`
- **HDFS Output (Top 50 Start Stations -> Top 3 Destinations):** `hdfs://namenode:8020/citibike/results/task_a4_top50_stations_top3_dests`

## 1. Top 20 Station-to-Station Routes Overall

| Rank | Start Station ID | Start Station Name | End Station ID | End Station Name | Trip Count |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `6876.04` | Central Park S & 6 Ave | `6876.04` | Central Park S & 6 Ave | `8,811` |
| 2 | `6912.01` | 7 Ave & Central Park South | `6912.01` | 7 Ave & Central Park South | `8,082` |
| 3 | `6599.01` | Roosevelt Island Tramway | `6599.01` | Roosevelt Island Tramway | `4,446` |
| 4 | `6839.15` | Central Park S & Grand Army Plaza | `6839.15` | Central Park S & Grand Army Plaza | `4,036` |
| 5 | `6104.01` | 55 Ave & Center Blvd | `6170.02` | Vernon Blvd & 50 Ave | `3,941` |
| 6 | `5944.01` | Franklin St & Dupont St | `6170.09` | Jackson Ave & 49 Ave | `3,833` |
| 7 | `6170.09` | Jackson Ave & 49 Ave | `5944.01` | Franklin St & Dupont St | `3,750` |
| 8 | `5374.01` | Norfolk St & Broome St | `5294.04` | Henry St & Grand St | `3,669` |
| 9 | `6170.02` | Vernon Blvd & 50 Ave | `6104.01` | 55 Ave & Center Blvd | `3,589` |
| 10 | `5294.04` | Henry St & Grand St | `5374.01` | Norfolk St & Broome St | `3,493` |
| 11 | `5470.12` | North Moore St & Greenwich St | `5216.07` | Vesey St & Greenwich St | `3,428` |
| 12 | `7100.07` | 5 Ave & E 72 St | `7100.07` | 5 Ave & E 72 St | `3,247` |
| 13 | `6140.05` | W 21 St & 6 Ave | `6266.06` | 9 Ave & W 22 St | `3,242` |
| 14 | `7020.02` | E 77 St & 1 Ave | `6925.09` | 2 Ave & E 72 St | `3,179` |
| 15 | `5379.10` | N 6 St & Bedford Ave | `5204.05` | S 4 St & Wythe Ave | `3,079` |
| 16 | `7020.02` | E 77 St & 1 Ave | `7092.06` | E 77 St & 3 Ave | `3,068` |
| 17 | `7141.07` | Central Park W & W 72 St | `7141.07` | Central Park W & W 72 St | `2,931` |
| 18 | `5379.10` | N 6 St & Bedford Ave | `5276.04` | S 2 St & Kent Ave | `2,854` |
| 19 | `7079.06` | Central Park W & W 68 St | `7079.06` | Central Park W & W 68 St | `2,810` |
| 20 | `7323.09` | 5 Ave & E 87 St | `7323.09` | 5 Ave & E 87 St | `2,792` |

## 2. Top 3 Destinations for Each of the 50 Busiest Start Stations

| Start Station Rank | Start Station ID | Start Station Name | Total Start Trips | Dest Rank | End Station ID | End Station Name | Route Trips |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `6140.05` | W 21 St & 6 Ave | `91,394` | 1 | `6266.06` | 9 Ave & W 22 St | `3,242` |
| 1 | `6140.05` | W 21 St & 6 Ave | `91,394` | 2 | `6306.06` | W 22 St & 10 Ave | `2,665` |
| 1 | `6140.05` | W 21 St & 6 Ave | `91,394` | 3 | `6224.05` | W 20 St & 8 Ave | `1,560` |
| 2 | `6233.04` | Pier 61 at Chelsea Piers | `85,729` | 1 | `5329.03` | West St & Chambers St | `2,620` |
| 2 | `6233.04` | Pier 61 at Chelsea Piers | `85,729` | 2 | `6072.11` | 8 Ave & W 16 St | `1,910` |
| 2 | `6233.04` | Pier 61 at Chelsea Piers | `85,729` | 3 | `6765.01` | 12 Ave & W 40 St | `1,581` |
| 3 | `5329.03` | West St & Chambers St | `77,908` | 1 | `5696.03` | Pier 40 - Hudson River Park | `2,669` |
| 3 | `5329.03` | West St & Chambers St | `77,908` | 2 | `6233.04` | Pier 61 at Chelsea Piers | `2,384` |
| 3 | `5329.03` | West St & Chambers St | `77,908` | 3 | `5329.03` | West St & Chambers St | `1,982` |
| 4 | `5788.13` | Lafayette St & E 8 St | `77,556` | 1 | `5905.12` | Broadway & E 14 St | `1,077` |
| 4 | `5788.13` | Lafayette St & E 8 St | `77,556` | 2 | `5659.05` | E 10 St & Ave A | `1,075` |
| 4 | `5788.13` | Lafayette St & E 8 St | `77,556` | 3 | `5788.15` | 4 Ave & E 12 St | `940` |
| 5 | `6331.01` | W 31 St & 7 Ave | `75,413` | 1 | `6197.08` | E 33 St & 1 Ave | `1,820` |
| 5 | `6331.01` | W 31 St & 7 Ave | `75,413` | 2 | `6079.03` | 1 Ave & E 30 St | `1,514` |
| 5 | `6331.01` | W 31 St & 7 Ave | `75,413` | 3 | `6122.09` | 2 Ave & E 29 St | `1,317` |
| 6 | `6492.08` | 9 Ave & W 33 St | `72,947` | 1 | `6266.06` | 9 Ave & W 22 St | `1,645` |
| 6 | `6492.08` | 9 Ave & W 33 St | `72,947` | 2 | `6726.01` | 11 Ave & W 41 St | `1,413` |
| 6 | `6492.08` | 9 Ave & W 33 St | `72,947` | 3 | `6190.08` | 9 Ave & W 18 St | `1,349` |
| 7 | `6726.01` | 11 Ave & W 41 St | `72,130` | 1 | `6535.04` | W 34 St & Hudson Blvd E | `2,534` |
| 7 | `6726.01` | 11 Ave & W 41 St | `72,130` | 2 | `6602.05` | W 42 St & 8 Ave | `2,492` |
| 7 | `6726.01` | 11 Ave & W 41 St | `72,130` | 3 | `6492.08` | 9 Ave & W 33 St | `2,339` |
| 8 | `5905.12` | Broadway & E 14 St | `71,497` | 1 | `5788.13` | Lafayette St & E 8 St | `1,339` |
| 8 | `5905.12` | Broadway & E 14 St | `71,497` | 2 | `5779.11` | Ave A & E 14 St | `1,125` |
| 8 | `5905.12` | Broadway & E 14 St | `71,497` | 3 | `5755.01` | Washington Pl & Broadway | `837` |
| 9 | `5905.14` | University Pl & E 14 St | `70,098` | 1 | `6072.06` | Greenwich Ave & 8 Ave | `1,472` |
| 9 | `5905.14` | University Pl & E 14 St | `70,098` | 2 | `6030.04` | W 13 St & 7 Ave | `1,422` |
| 9 | `5905.14` | University Pl & E 14 St | `70,098` | 3 | `5755.14` | University Pl & E 8 St | `1,078` |
| 10 | `6948.10` | Broadway & W 58 St | `67,288` | 1 | `6948.10` | Broadway & W 58 St | `2,779` |
| 10 | `6948.10` | Broadway & W 58 St | `67,288` | 2 | `7059.08` | West End Ave & W 60 St | `1,430` |
| 10 | `6948.10` | Broadway & W 58 St | `67,288` | 3 | `7059.01` | 11 Ave & W 59 St | `1,067` |
| 11 | `5779.11` | Ave A & E 14 St | `65,667` | 1 | `5626.07` | E 7 St & Ave A | `2,239` |
| 11 | `5779.11` | Ave A & E 14 St | `65,667` | 2 | `5545.01` | E 7 St & Ave C | `2,115` |
| 11 | `5779.11` | Ave A & E 14 St | `65,667` | 3 | `5659.11` | E 11 St & Ave B | `1,873` |
| 12 | `6912.01` | 7 Ave & Central Park South | `65,510` | 1 | `6912.01` | 7 Ave & Central Park South | `8,082` |
| 12 | `6912.01` | 7 Ave & Central Park South | `65,510` | 2 | `7323.09` | 5 Ave & E 87 St | `2,198` |
| 12 | `6912.01` | 7 Ave & Central Park South | `65,510` | 3 | `7141.07` | Central Park W & W 72 St | `1,584` |
| 13 | `6197.08` | E 33 St & 1 Ave | `65,203` | 1 | `6331.01` | W 31 St & 7 Ave | `2,455` |
| 13 | `6197.08` | E 33 St & 1 Ave | `65,203` | 2 | `6280.12` | E 32 St & Park Ave | `2,192` |
| 13 | `6197.08` | E 33 St & 1 Ave | `65,203` | 3 | `6197.11` | 2 Ave & E 31 St | `1,811` |
| 14 | `6459.07` | W 30 St & 10 Ave | `64,364` | 1 | `6450.05` | 8 Ave & W 31 St | `1,082` |
| 14 | `6459.07` | W 30 St & 10 Ave | `64,364` | 2 | `6459.07` | W 30 St & 10 Ave | `1,023` |
| 14 | `6459.07` | W 30 St & 10 Ave | `64,364` | 3 | `6233.04` | Pier 61 at Chelsea Piers | `832` |
| 15 | `6364.07` | 6 Ave & W 33 St | `64,292` | 1 | `6197.08` | E 33 St & 1 Ave | `1,858` |
| 15 | `6364.07` | 6 Ave & W 33 St | `64,292` | 2 | `6593.15` | 6 Ave & W 45 St | `1,117` |
| 15 | `6364.07` | 6 Ave & W 33 St | `64,292` | 3 | `6280.12` | E 32 St & Park Ave | `910` |
| 16 | `6173.08` | Broadway & W 25 St | `64,013` | 1 | `6289.06` | Broadway & W 29 St | `935` |
| 16 | `6173.08` | Broadway & W 25 St | `64,013` | 2 | `6339.06` | W 25 St & 9 Ave | `780` |
| 16 | `6173.08` | Broadway & W 25 St | `64,013` | 3 | `6331.01` | W 31 St & 7 Ave | `757` |
| 17 | `5980.10` | E 17 St & Broadway | `63,751` | 1 | `6140.05` | W 21 St & 6 Ave | `1,112` |
| 17 | `5980.10` | E 17 St & Broadway | `63,751` | 2 | `5854.09` | 1 Ave & E 18 St | `922` |
| 17 | `5980.10` | E 17 St & Broadway | `63,751` | 3 | `6098.10` | Broadway & E 21 St | `873` |
| 18 | `6450.05` | 8 Ave & W 31 St | `63,664` | 1 | `6747.07` | 8 Ave & W 49 St | `1,049` |
| 18 | `6450.05` | 8 Ave & W 31 St | `63,664` | 2 | `6726.01` | 11 Ave & W 41 St | `997` |
| 18 | `6450.05` | 8 Ave & W 31 St | `63,664` | 3 | `6756.01` | W 43 St & 10 Ave | `872` |
| 19 | `5374.01` | Norfolk St & Broome St | `63,143` | 1 | `5294.04` | Henry St & Grand St | `3,669` |
| 19 | `5374.01` | Norfolk St & Broome St | `63,143` | 2 | `5335.07` | Grand St & Samuel Dickstein Plaza | `1,271` |
| 19 | `5374.01` | Norfolk St & Broome St | `63,143` | 3 | `5303.06` | Clinton St & Grand St | `985` |
| 20 | `5492.05` | Cleveland Pl & Spring St | `62,554` | 1 | `5788.13` | Lafayette St & E 8 St | `1,190` |
| 20 | `5492.05` | Cleveland Pl & Spring St | `62,554` | 2 | `5492.05` | Cleveland Pl & Spring St | `839` |
| 20 | `5492.05` | Cleveland Pl & Spring St | `62,554` | 3 | `5561.06` | Lafayette St & Jersey St | `661` |
| 21 | `6822.09` | 1 Ave & E 68 St | `61,908` | 1 | `6464.09` | E 44 St & Lexington Ave | `1,286` |
| 21 | `6822.09` | 1 Ave & E 68 St | `61,908` | 2 | `7020.02` | E 77 St & 1 Ave | `1,217` |
| 21 | `6822.09` | 1 Ave & E 68 St | `61,908` | 3 | `6584.12` | E 47 St & Park Ave | `1,150` |
| 22 | `6072.06` | Greenwich Ave & 8 Ave | `61,882` | 1 | `6072.11` | 8 Ave & W 16 St | `1,537` |
| 22 | `6072.06` | Greenwich Ave & 8 Ave | `61,882` | 2 | `6039.06` | Washington St & Gansevoort St | `1,191` |
| 22 | `6072.06` | Greenwich Ave & 8 Ave | `61,882` | 3 | `6233.04` | Pier 61 at Chelsea Piers | `1,173` |
| 23 | `6602.03` | W 41 St & 8 Ave | `59,157` | 1 | `6626.01` | E 48 St & 5 Ave | `1,841` |
| 23 | `6602.03` | W 41 St & 8 Ave | `59,157` | 2 | `6816.07` | 8 Ave & W 52 St | `917` |
| 23 | `6602.03` | W 41 St & 8 Ave | `59,157` | 3 | `6584.12` | E 47 St & Park Ave | `818` |
| 24 | `6098.10` | Broadway & E 21 St | `58,676` | 1 | `5971.09` | E 22 St & 2 Ave | `970` |
| 24 | `6098.10` | Broadway & E 21 St | `58,676` | 2 | `5886.13` | E 20 St & FDR Dr | `930` |
| 24 | `6098.10` | Broadway & E 21 St | `58,676` | 3 | `5905.14` | University Pl & E 14 St | `809` |
| 25 | `6257.03` | W 24 St & 7 Ave | `57,773` | 1 | `6459.04` | 10 Ave & W 28 St | `1,263` |
| 25 | `6257.03` | W 24 St & 7 Ave | `57,773` | 2 | `6266.06` | 9 Ave & W 22 St | `1,126` |
| 25 | `6257.03` | W 24 St & 7 Ave | `57,773` | 3 | `6339.06` | W 25 St & 9 Ave | `939` |
| 26 | `6526.05` | 8 Ave & W 38 St | `57,710` | 1 | `6747.07` | 8 Ave & W 49 St | `1,348` |
| 26 | `6526.05` | 8 Ave & W 38 St | `57,710` | 2 | `6816.07` | 8 Ave & W 52 St | `1,016` |
| 26 | `6526.05` | 8 Ave & W 38 St | `57,710` | 3 | `6726.01` | 11 Ave & W 41 St | `816` |
| 27 | `6876.04` | Central Park S & 6 Ave | `57,164` | 1 | `6876.04` | Central Park S & 6 Ave | `8,811` |
| 27 | `6876.04` | Central Park S & 6 Ave | `57,164` | 2 | `6912.01` | 7 Ave & Central Park South | `2,612` |
| 27 | `6876.04` | Central Park S & 6 Ave | `57,164` | 3 | `7323.09` | 5 Ave & E 87 St | `2,253` |
| 28 | `6756.01` | W 43 St & 10 Ave | `56,992` | 1 | `6890.01` | W 53 St & 10 Ave | `1,151` |
| 28 | `6756.01` | W 43 St & 10 Ave | `56,992` | 2 | `6955.01` | W 56 St & 10 Ave | `1,129` |
| 28 | `6756.01` | W 43 St & 10 Ave | `56,992` | 3 | `6492.08` | 9 Ave & W 33 St | `1,038` |
| 29 | `5763.03` | Carmine St & 6 Ave | `56,959` | 1 | `5730.08` | Greenwich St & W Houston St | `1,095` |
| 29 | `5763.03` | Carmine St & 6 Ave | `56,959` | 2 | `6140.05` | W 21 St & 6 Ave | `1,028` |
| 29 | `5763.03` | Carmine St & 6 Ave | `56,959` | 3 | `5905.14` | University Pl & E 14 St | `812` |
| 30 | `6765.01` | 12 Ave & W 40 St | `55,249` | 1 | `6765.01` | 12 Ave & W 40 St | `2,045` |
| 30 | `6765.01` | 12 Ave & W 40 St | `55,249` | 2 | `6233.04` | Pier 61 at Chelsea Piers | `2,005` |
| 30 | `6765.01` | 12 Ave & W 40 St | `55,249` | 3 | `5329.03` | West St & Chambers St | `1,774` |
| 31 | `6289.06` | Broadway & W 29 St | `54,838` | 1 | `6173.08` | Broadway & W 25 St | `908` |
| 31 | `6289.06` | Broadway & W 29 St | `54,838` | 2 | `6122.09` | 2 Ave & E 29 St | `734` |
| 31 | `6289.06` | Broadway & W 29 St | `54,838` | 3 | `5980.11` | Broadway & E 19 St | `703` |
| 32 | `6072.11` | 8 Ave & W 16 St | `54,174` | 1 | `6233.04` | Pier 61 at Chelsea Piers | `1,766` |
| 32 | `6072.11` | 8 Ave & W 16 St | `54,174` | 2 | `6450.05` | 8 Ave & W 31 St | `1,376` |
| 32 | `6072.11` | 8 Ave & W 16 St | `54,174` | 3 | `6306.06` | W 22 St & 10 Ave | `1,175` |
| 33 | `6432.09` | Park Ave & E 42 St | `54,165` | 1 | `6197.08` | E 33 St & 1 Ave | `1,362` |
| 33 | `6432.09` | Park Ave & E 42 St | `54,165` | 2 | `6131.13` | E 27 St & Park Ave S | `878` |
| 33 | `6432.09` | Park Ave & E 42 St | `54,165` | 3 | `6131.1` | E 24 St & Park Ave S | `872` |
| 34 | `6039.06` | Washington St & Gansevoort St | `54,081` | 1 | `5329.03` | West St & Chambers St | `1,442` |
| 34 | `6039.06` | Washington St & Gansevoort St | `54,081` | 2 | `6039.06` | Washington St & Gansevoort St | `1,159` |
| 34 | `6039.06` | Washington St & Gansevoort St | `54,081` | 3 | `6072.06` | Greenwich Ave & 8 Ave | `1,106` |
| 35 | `5303.08` | Canal St & Rutgers St | `53,521` | 1 | `5294.04` | Henry St & Grand St | `2,353` |
| 35 | `5303.08` | Canal St & Rutgers St | `53,521` | 2 | `5335.07` | Grand St & Samuel Dickstein Plaza | `1,306` |
| 35 | `5303.08` | Canal St & Rutgers St | `53,521` | 3 | `5303.06` | Clinton St & Grand St | `859` |
| 36 | `5340.01` | N 7 St & Driggs Ave | `53,181` | 1 | `5276.04` | S 2 St & Kent Ave | `2,093` |
| 36 | `5340.01` | N 7 St & Driggs Ave | `53,181` | 2 | `5235.10` | Driggs Ave & S 2 St | `1,814` |
| 36 | `5340.01` | N 7 St & Driggs Ave | `53,181` | 3 | `5204.05` | S 4 St & Wythe Ave | `1,691` |
| 37 | `7059.08` | West End Ave & W 60 St | `53,016` | 1 | `6948.10` | Broadway & W 58 St | `1,748` |
| 37 | `7059.08` | West End Ave & W 60 St | `53,016` | 2 | `7207.08` | W 70 St & Amsterdam Ave | `1,452` |
| 37 | `7059.08` | West End Ave & W 60 St | `53,016` | 3 | `7059.08` | West End Ave & W 60 St | `996` |
| 38 | `6747.07` | 8 Ave & W 49 St | `52,839` | 1 | `6824.07` | W 47 St & 10 Ave | `1,315` |
| 38 | `6747.07` | 8 Ave & W 49 St | `52,839` | 2 | `6890.01` | W 53 St & 10 Ave | `1,291` |
| 38 | `6747.07` | 8 Ave & W 49 St | `52,839` | 3 | `6926.01` | W 52 St & 11 Ave | `1,031` |
| 39 | `5297.02` | Vesey Pl & River Terrace | `52,223` | 1 | `5470.12` | North Moore St & Greenwich St | `2,388` |
| 39 | `5297.02` | Vesey Pl & River Terrace | `52,223` | 2 | `5368.03` | River Ter & Warren St | `1,142` |
| 39 | `5297.02` | Vesey Pl & River Terrace | `52,223` | 3 | `5175.08` | Fulton St & Broadway | `927` |
| 40 | `7175.05` | Columbus Ave & W 72 St | `52,139` | 1 | `7175.05` | Columbus Ave & W 72 St | `1,040` |
| 40 | `7175.05` | Columbus Ave & W 72 St | `52,139` | 2 | `7052.01` | W 63 St & Broadway | `1,009` |
| 40 | `7175.05` | Columbus Ave & W 72 St | `52,139` | 3 | `6986.07` | Columbus Ave & W 59 St | `974` |
| 41 | `5847.01` | Christopher St & Greenwich St | `51,568` | 1 | `6039.06` | Washington St & Gansevoort St | `1,045` |
| 41 | `5847.01` | Christopher St & Greenwich St | `51,568` | 2 | `6233.04` | Pier 61 at Chelsea Piers | `1,027` |
| 41 | `5847.01` | Christopher St & Greenwich St | `51,568` | 3 | `5329.03` | West St & Chambers St | `944` |
| 42 | `5382.06` | Grand St & Elizabeth St | `51,126` | 1 | `5303.06` | Clinton St & Grand St | `1,204` |
| 42 | `5382.06` | Grand St & Elizabeth St | `51,126` | 2 | `5374.01` | Norfolk St & Broome St | `1,033` |
| 42 | `5382.06` | Grand St & Elizabeth St | `51,126` | 3 | `5294.04` | Henry St & Grand St | `669` |
| 43 | `5303.06` | Clinton St & Grand St | `51,122` | 1 | `5294.04` | Henry St & Grand St | `2,787` |
| 43 | `5303.06` | Clinton St & Grand St | `51,122` | 2 | `5190.09` | Clinton St & Cherry St | `1,357` |
| 43 | `5303.06` | Clinton St & Grand St | `51,122` | 3 | `5335.07` | Grand St & Samuel Dickstein Plaza | `1,204` |
| 44 | `5880.02` | W 4 St & 7 Ave S | `51,019` | 1 | `5905.14` | University Pl & E 14 St | `736` |
| 44 | `5880.02` | W 4 St & 7 Ave S | `51,019` | 2 | `6140.05` | W 21 St & 6 Ave | `681` |
| 44 | `5880.02` | W 4 St & 7 Ave S | `51,019` | 3 | `6072.06` | Greenwich Ave & 8 Ave | `678` |
| 45 | `5184.08` | West St & Liberty St | `50,974` | 1 | `5001.08` | Little West St & 1 Pl | `1,518` |
| 45 | `5184.08` | West St & Liberty St | `50,974` | 2 | `5329.03` | West St & Chambers St | `1,476` |
| 45 | `5184.08` | West St & Liberty St | `50,974` | 3 | `5184.08` | West St & Liberty St | `1,199` |
| 46 | `5308.04` | Metropolitan Ave & Bedford Ave | `50,952` | 1 | `5187.03` | Hope St & Union Ave | `1,484` |
| 46 | `5308.04` | Metropolitan Ave & Bedford Ave | `50,952` | 2 | `5134.09` | Broadway & Kent Ave | `1,130` |
| 46 | `5308.04` | Metropolitan Ave & Bedford Ave | `50,952` | 3 | `5156.05` | S 4 St & Rodney St | `1,086` |
| 47 | `5593.01` | E 1 St & 1 Ave | `50,633` | 1 | `5476.03` | E 2 St & Ave C | `1,229` |
| 47 | `5593.01` | E 1 St & 1 Ave | `50,633` | 2 | `5746.14` | E 11 St & 1 Ave | `914` |
| 47 | `5593.01` | E 1 St & 1 Ave | `50,633` | 3 | `5545.01` | E 7 St & Ave C | `867` |
| 48 | `6230.02` | 1 Ave & E 38 St | `50,142` | 1 | `6303.02` | 1 Ave & E 42 St | `1,109` |
| 48 | `6230.02` | 1 Ave & E 38 St | `50,142` | 2 | `6197.11` | 2 Ave & E 31 St | `932` |
| 48 | `6230.02` | 1 Ave & E 38 St | `50,142` | 3 | `6389.09` | E 39 St & Lexington Ave | `843` |
| 49 | `6364.10` | 6 Ave & W 34 St | `50,035` | 1 | `6197.08` | E 33 St & 1 Ave | `1,188` |
| 49 | `6364.10` | 6 Ave & W 34 St | `50,035` | 2 | `6593.15` | 6 Ave & W 45 St | `704` |
| 49 | `6364.10` | 6 Ave & W 34 St | `50,035` | 3 | `6492.08` | 9 Ave & W 33 St | `683` |
| 50 | `5679.08` | Bleecker St & Crosby St | `49,996` | 1 | `5788.13` | Lafayette St & E 8 St | `826` |
| 50 | `5679.08` | Bleecker St & Crosby St | `49,996` | 2 | `5636.11` | Great Jones St | `730` |
| 50 | `5679.08` | Bleecker St & Crosby St | `49,996` | 3 | `5515.02` | E 2 St & Ave B | `643` |
