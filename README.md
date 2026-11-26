\# AI Meeting Notes Organizer



A Python application that uses Google Gemini to transform unstructured meeting notes into organized JSON data.



\## Features



\- Generate concise meeting summaries

\- Extract key decisions

\- Identify action items, owners, and deadlines

\- Identify the next meeting date

\- Save organized meeting notes to a JSON file

\- Validate empty input

\- Handle Gemini API and JSON parsing errors



\## Technologies



\- Python

\- Google Gemini API

\- Google GenAI Python SDK

\- JSON



\## Installation



1\. Clone the repository:



&#x20;  ```bash

&#x20;  git clone https://github.com/LesibaG/ai-meeting-notes-organizer.git

&#x20;  cd ai-meeting-notes-organizer

&#x20;  ```



2\. Create a virtual environment:



&#x20;  ```bash

&#x20;  python -m venv .venv

&#x20;  ```



3\. Activate it in Windows PowerShell:



&#x20;  ```powershell

&#x20;  .\\.venv\\Scripts\\Activate.ps1

&#x20;  ```



4\. Install dependencies:



&#x20;  ```bash

&#x20;  python -m pip install -r requirements.txt

&#x20;  ```



5\. Configure your own Gemini API key using the `GEMINI\_API\_KEY` environment variable.



6\. Run:



&#x20;  ```bash

&#x20;  python main.py

&#x20;  ```



\## Example Input



David will prepare the sales report by Friday. Mary will review the marketing budget. The next meeting is Monday.



\## Example Output



```json

{

&#x20;   "summary": "David will prepare the sales report by Friday and Mary will review the marketing budget. The next meeting is scheduled for Monday.",

&#x20;   "key\_decisions": \[],

&#x20;   "action\_items": \[

&#x20;       {

&#x20;           "task": "Prepare the sales report",

&#x20;           "owner": "David",

&#x20;           "deadline": "Friday"

&#x20;       },

&#x20;       {

&#x20;           "task": "Review the marketing budget",

&#x20;           "owner": "Mary",

&#x20;           "deadline": null

&#x20;       }

&#x20;   ],

&#x20;   "next\_meeting": "Monday"

}

```



\## Limitations



\- Processes one meeting at a time

\- Overwrites the previous saved meeting

\- Requires an internet connection and Gemini API access

\- AI-generated information should be reviewed for accuracy

\- Does not yet include automated tests or comprehensive output validation



\## Future Improvements



\- Support multiple saved meetings

\- Add automated tests

\- Add structured output validation

\- Build a web interface

\- Export meeting summaries to additional formats



\## Author



LesibaG



Built as part of a practical AI engineering portfolio.

