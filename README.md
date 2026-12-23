# How old are company job ads? Figures from 62,618 ads

What 1,615 companies had open on their own career sites on December 22, 2026, plus a small free script to get the same age figures for the companies you choose.

The companies use Greenhouse or Ashby to publish their jobs. The sample is not the whole market: it is mostly technology companies, and the ten largest boards hold 23% of the ads.

## More than a third are over 90 days old

| | Ashby | Greenhouse |
|---|---|---|
| Open ads | 26,457 | 36,161 |
| Median age | 50 days | 57 days |
| Older than 90 days | 33% | 38% |
| Posted in the last 7 days | 3,603 | 3,153 |

An old ad is not always a dead one: a company can keep one ad open and hire from it several times. The age counts from the first day the ad was published.

## Fewer than half show the pay

44% of the ads publish a salary: 53% on Ashby and 38% on Greenhouse.

Middle of the published yearly range, US dollar ads only:

| Group | Ads | With USD pay | Median |
|---|---|---|---|
| Software (engineer, developer, full stack, front end, back end) | 5,083 | 2,047 | $222,000 |
| Account executive | 2,642 | 723 | $230,660 |
| Product manager | 1,441 | 509 | $207,500 |
| Sales or business development rep | 735 | 209 | $85,000 |
| Forward deployed (engineers and other roles) | 657 | 293 | $209,500 |
| Recruiter or talent acquisition | 623 | 231 | $170,000 |
| Customer success | 589 | 207 | $154,500 |
| Data or analytics engineer | 352 | 122 | $202,491 |

Each group counts every ad whose title contains one of those words, at any level. These are not average salaries for each job. They only cover the companies in this sample that publish pay, and sales ranges may include commission.

## Try it with your own companies

Python 3.11 or newer, nothing to install:

```
python hiring_stats.py greenhouse:stripe ashby:ramp
```

The name is the last part of the company's job board address: `jobs.ashbyhq.com/ramp` is `ashby:ramp`. The script waits one second between companies. It gives the age figures, not the salaries.

## Search all the companies at once

We also make [Career Site Jobs Scraper](https://apify.com/datavigia/company-careers-monitor), a paid tool on Apify. It searches these 1,600+ companies by title, place, salary and date, and can return only the jobs that are new since the last time. It costs $2 per 1,000 jobs.

---

Made with the help of AI. The figures were calculated from the job boards, not estimated. Not affiliated with Greenhouse, Ashby or the companies mentioned.
