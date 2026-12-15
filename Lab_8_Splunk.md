## Lab 8 **Splunk**

## Overview
This lab demonstrates the use of Splunk SPL (search processing language) to mine Apache web server logs for the Buttercup games dataset. The analysis is split into two main phases, first of identifying potential security anomalies such as reconnaissance and file enumeration and second extracting business intelligence such as sales metrics and user environment.

## Key elements of learning
* **SPL Fundamentals**: Learned how to write search processing language queries to filter and extract data from large Apache web server logs.
* **Data formatting and visualisation**: Gained hands on experience using pipe commands such as | top, | stats, and | chart. to transform raw log events into clean statistical tables and visual graphs.
* **Dual purpose log analysis**: Realising that the exact same dataset can be mined for two completely different purpose such as threat hunting (identifying reconnaissance IP addresses sweeping for passwords.pdf) and business analytics (mapping productId's to successful checkout events).
* **Field Extraction**: Learned how to use specific log fields such as clientip, status, and categoryId to track both attacker behavior and customer trends.
  
## Key difficulties
* **Raw searches & Piped Commands**: It was a little tricky to understand the difference between running a basic keyword search which highlights text in the raw event logs and using a piped command to actually parse that data into a statistical table.
* **Reading raw log syntax**: Parsing the raw Apache log strings took some getting used to specifically learning how to visually separate the URL/URI parameters from the long browser user agent strings bundled in the same event.
* **Navigating the Splunk GUI**: It took a bit of trial and error to get use to the Splunk interface, specifically remembering when to switch between the Events, Statistics, and Visualisation tabs depending on whether i was viewing raw logs or aggregated chart date.
## Supporting screenshots
<img width="2558" height="1302" alt="image" src="https://github.com/user-attachments/assets/a9fa1891-e99d-4a3d-96b4-dc9bb6093067" />

**Screenshot-1:** Raw search filtering for all HTTP Get requests to establish traffic, returning 24,866 total events across the web server logs.

<img width="2555" height="1328" alt="image" src="https://github.com/user-attachments/assets/d445da13-d0b7-4c4c-8eee-273fb355e126" />

**Screenshot-2:** Expanding a single raw log event to demonstrate how Splunk automatically parses the data into structured fields such as clientip, status, and url.

<img width="2518" height="1265" alt="image" src="https://github.com/user-attachments/assets/d53f9a8e-42a2-4323-8ee5-b022e493d312" />

**Screenshot-3:** Utilising the | top command to aggregate data and identify the most active client IP addresses accessing the site.

<img width="2558" height="1127" alt="image" src="https://github.com/user-attachments/assets/c9668d17-ce9c-4ad0-83ce-a0238ad1aebf" />

**Screenshot-4:** Generating a statistical table of the top HTTP status codes to evaluate site health and highlight the frequency of server errors and missing pages.

<img width="2558" height="1293" alt="image" src="https://github.com/user-attachments/assets/40273b32-65e5-4017-8625-5d2b11f87316" />

**Screenshot-5:** Narrowing the search parameters to isolate failed requests (status=404) to begin investigating potential malicious reconnaissance or broken links

<img width="2551" height="1265" alt="image" src="https://github.com/user-attachments/assets/b88cae46-982e-4a93-b54e-0ed5863b30f4" />

**Screenshot-6:** Utilising the | top command to identify the primaryu host IP addresses responsible for the 404 file not found errors indicating a reconnaissance sweep.

<img width="2558" height="1282" alt="image" src="https://github.com/user-attachments/assets/6b06cec8-7816-46c7-b0bd-8399ca340166" />

**Screenshot-7:** Filtering raw logs for a specific IP address (87.194.216.51) alongside the 404 status code to analyse the exact URLs and directories being probed.

<img width="2558" height="1263" alt="image" src="https://github.com/user-attachments/assets/c512cce8-4fe8-4d14-982c-51384fcfd714" />

**Screenshot-8:** Conducting a global search for attempts to access a highly sensitive files (passwords.pdf) and aggregating the top client IP addresses engaged in this suspicious activity.

<img width="2544" height="1018" alt="image" src="https://github.com/user-attachments/assets/db943c5b-ee9d-4c1b-93fb-f6536b169102" />

**Screenshot-9:** Changing to business intelligence by filtering for successful purchases (status=200 action=purchase) and mapping the volume of sales across product categories.

<img width="2558" height="1065" alt="image" src="https://github.com/user-attachments/assets/2b532201-eff5-4504-8823-9a3810e0f3e6" />

**Screenshot-10:** Identifying lost revenue and broken links by filtering for unsuccessful purchase attempts (status!=200) and aggregating the errors by game category.

<img width="2558" height="1251" alt="image" src="https://github.com/user-attachments/assets/aa3ce5de-a460-47bc-9fa1-ab4dc7fd8cc1" />

**Screenshot-11:** Converting the statistical data of unsuccessful purchases into a clear Trellis bar chart to easily identify which game categories are experiencing the highest failure rates.

<img width="2558" height="1270" alt="image" src="https://github.com/user-attachments/assets/9e4cee2d-e6d4-4a24-8e00-c63b1635f79a" />

**Screenshot-12:** Extracting User Agent data to identify the most popular web browsers accessing the site, providing actionable intelligence for the web development team.

<img width="2558" height="1242" alt="image" src="https://github.com/user-attachments/assets/8a737dab-7e29-4c8e-b2ed-9c2177149844" />

**Screenshot-13:** Using the eval and searchamatch functions to map raw user agents strings into three distinct browser categories (Safari, Chrome, Mozilla), visualised as a bar chart.

<img width="2558" height="1319" alt="image" src="https://github.com/user-attachments/assets/e85b96a6-76ee-47fb-9961-549c07a667e6" />

**Screenshot-14:** Filtering raw events by a specific client IP and POST method to clearly identify how shopping cart variables like (action=purchases and productId) are passed through the URI string.

<img width="2558" height="1158" alt="image" src="https://github.com/user-attachments/assets/26f388ad-8176-4fdb-a21c-285e5d0f6f01" />

**Screenshot-15:** Querying successful POST purchase actions and utilising the | top command to rank individual product IDs by totatl sales volume.

<img width="2558" height="973" alt="image" src="https://github.com/user-attachments/assets/4b5df941-c5e3-48e1-b88e-66c36cff66ff" />

**Screenshot-16:** Using the cart.do logs to trace the top selling product ID (wc-sh-g04) back to its parent category, confirming it belongs to the SHOOTER genre.

<img width="2558" height="1006" alt="image" src="https://github.com/user-attachments/assets/b1d82a1c-5994-47ba-af94-dd7206814654" />

**Screenshot-17:** Performing a reverse lookup on the STRATEGY category to extract and rank all specific product IDs associated with strategy genre.

