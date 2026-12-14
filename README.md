# Park Wait Tracker

An original, growing dataset of theme park wait times, collected every 15 minutes for the [Worth the Wait? A Guest Experience Study](https://ariannatucker.github.io/worth-the-wait/) by Arianna Tucker (UC Berkeley).

**Powered by [Queue-Times.com](https://queue-times.com/)**

## What it records

Every 15 minutes, a GitHub Action reads the current posted wait and open/closed status of every ride at:

- **Walt Disney World:** Magic Kingdom, EPCOT, Hollywood Studios, Animal Kingdom
- **Disneyland Resort:** Disneyland, Disney California Adventure
- **Universal Orlando:** Universal Studios Florida, Islands of Adventure, Epic Universe
- **Universal Studios Hollywood**

Rows are added to `data/YYYY-MM.csv`, one file per month.

| Column | Meaning |
|---|---|
| `collected_utc` | When this snapshot was taken (UTC) |
| `park_id`, `park` | Queue-Times park ID and name |
| `land` | Area of the park |
| `ride_id`, `ride` | Queue-Times ride ID and name |
| `is_open` | Whether the ride was operating |
| `wait_minutes` | Posted standby wait in minutes |
| `last_updated_utc` | When Queue-Times last updated that ride |

Times are UTC: subtract 5 hours for Florida (4 in daylight time) and 8 for California (7 in daylight time).

## Why

Public wait-time datasets mostly end in 2020, before paid Lightning Lane and Epic Universe. This tracker builds a current record from the paid-access era, to study questions like how a new park changes nearby lines and when rides go down.

## Notes

- Posted waits are what the park displays, not what guests actually wait.
- GitHub sometimes runs scheduled jobs late or skips one during busy periods, so gaps of 30+ minutes are normal.
- In public repositories, GitHub turns off scheduled workflows after 60 days with no repository activity. If collection stops, open the **Actions** tab and re-enable it.

## Load it in R

```r
files <- list.files("data", pattern = "\\.csv$", full.names = TRUE)
waits <- do.call(rbind, lapply(files, read.csv))
waits$collected_utc <- as.POSIXct(waits$collected_utc, format = "%Y-%m-%dT%H:%M:%SZ", tz = "UTC")
```
