# Sem3Exam_Raspberry

Raspberry Pi med Sense HAT til overvågning af strømpriser.

REST API:
https://sem3examapi-epe2azbde0gydud3.norwayeast-01.azurewebsites.net/

## Python-scripts

- `auth.py`: Logger ind og henter brugerprofilen fra REST API'et.
- `fetch_prices.py`: Henter strømpriser, prisområde og prisgrænser og gemmer dem i `prices.json`.
- `power_price.py`: Læser `prices.json` og viser det aktuelle prisniveau på Sense HAT.
- `input.py`: Sender dato, tidspunkt og prisområde til Start-endpointet, når joysticket trykkes ind.

## Farver på Sense HAT

- Grøn: Billig strøm
- Gul: Moderat strømpris
- Rød: Dyr strøm
- Blåt blink: Gennemført POST-anmodning
- Lilla blink: Joystick-lytteren er startet

## Manuel kørsel

```bash
python3 fetch_prices.py
python3 power_price.py
python3 input.py
```

Cron bruges til at hente strømpriser og opdatere displayet hvert 15. minut samt starte joystick-lytteren ved opstart.
