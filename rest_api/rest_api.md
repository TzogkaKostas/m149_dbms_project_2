# REST API Documentation

Example: http://127.0.0.1:5000/query/2?crime_code=354&start_time=1000&end_time=1800

## Query 1

**URL:**\
`GET /query/1`

**Query Parameters:**

| Parameter    |
| ------------ |
| `start_time` |
| `end_time`   |

---

## Query 2

**URL:**\
`GET /query/2`

**Query Parameters:**

| Parameter    |
| ------------ |
| `crime_code` |
| `start_time` |
| `end_time`   |

---

## Query 3

**URL:**\
`GET /query/3`

**Query Parameters:**

| Parameter  |
| ---------- |
| `date_occ` |

---

## Query 4

**URL:**\
`GET /query/4`

**Query Parameters:**

| Parameter    |
| ------------ |
| `start_time` |
| `end_time`   |

---

## Query 5

**URL:**\
`GET /query/5`

---

## Query 6

**URL:**\
`GET /query/6`

**Query Parameters:**

| Parameter  |
| ---------- |
| `date_occ` |

---

## Query 7

**URL:**\
`GET /query/7`

---

## Query 8

**URL:**\
`GET /query/8`

---

## Query 9

**URL:**\
`GET /query/9`

---

## Query 10

**URL:**\
`GET /query/10`

**Query Parameters:**

| Parameter |
| --------- |
| `name`    |

---

## Insert Upvote

**URL:**\
`POST /upvote`

**Request Body :**

| Parameter      |
| -------------- |
| `DR_NO`        |
| `name`         |
| `email`        |
| `badge_number` |

**Request Body Example :**
{
  "DR_NO": 201215562,
  "name": "george papado",
  "email": "k.papado@example.com",
  "badge_number": 9999
}

---

## Insert Report

**URL:**\
`POST /report`

**Request Body :**

**Request Body:**

| Parameter        |
| --------------- |
| `DR_NO`         |
| `Date Rptd`     |
| `DATE OCC`      |
| `TIME OCC`      |
| `AREA`          |
| `AREA NAME`     |
| `Rpt Dist No`   |
| `Part 1-2`      |
| `Crm Cd`        |
| `Crm Cd Desc`   |
| `Mocodes`       |
| `Vict Age`      |
| `Vict Sex`      |
| `Vict Descent`  |
| `Premis Cd`     |
| `Premis Desc`   |
| `Weapon Used Cd`|
| `Weapon Desc`   |
| `Status`        |
| `Status Desc`   |
| `Crm Cd 1`      |
| `Crm Cd 2`      |
| `Crm Cd 3`      |
| `Crm Cd 4`      |
| `LOCATION`      |
| `Cross Street`  |
| `LAT`           |
| `LON`           |

**Request Body Example :**
{
  "DR_NO": 190326475,
  "Date Rptd": "03/01/2020 12:00:00 AM",
  "DATE OCC": "03/01/2020 12:00:00 AM",
  "TIME OCC": "2130",
  "AREA": 7,
  "AREA NAME": "Wilshire",
  "Rpt Dist No": 784,
  "Part 1-2": 1,
  "Crm Cd": 510,
  "Crm Cd Desc": "VEHICLE - STOLEN",
  "Mocodes": null,
  "Vict Age": 0,
  "Vict Sex": "M",
  "Vict Descent": "O",
  "Premis Cd": 101,
  "Premis Desc": "STREET",
  "Weapon Used Cd": null,
  "Weapon Desc": null,
  "Status": "AA",
  "Status Desc": "Adult Arrest",
  "Crm Cd 1": 510,
  "Crm Cd 2": 998,
  "Crm Cd 3": null,
  "Crm Cd 4": null,
  "LOCATION": "1900 S  LONGWOOD                     AV",
  "Cross Street": null,
  "LAT": 34.0375,
  "LON": -118.3506
}

---
