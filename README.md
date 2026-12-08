# llm-archives

### Instructions

Click the "Use this template" button for this repository and choose "Create a new repository". You can give it the same name (llm-archives).

Once it's ready, go to [Groq](https://console.groq.com/keys) and follow the directions to get an API key. You'll need to login (or create an account if you don't have one).

Copy the API key value and then click on the Settings of your GitHub repository and click on "Secrets and variables" on the left side, then choose "Codespaces"

Click the green "New Repository Secret" button and paste your API Key into the "Secret" box, then put GROQ_API_KEY in the Name box above it. Click "Add Secret" and click on the name of the repository to return to the main page.

From there, click the green "Code" button and create a new Codespace in the Codespaces tab.

In the Terminal type the following: pip install requests groq beautifulsoup4 feedparser and hit enter.

Then type: python get_stories.py

You should see a file called maryland_matters_posts.json appear. Let's look at it. It contains some details of recent Maryland Matters stories.

If existing stories contain only summaries, run `python get_stories.py --refresh`
to re-download the full text of every saved story. Regular runs also retry
summary-only stories when they are the latest story in a category.

Back in the Terminal, type: python entity_extraction.py and watch the output.
The script waits two seconds between Groq requests to help reduce rate limits.


### Response
I have been maxing out my Claude every freaking day when I could have maybe just been doing this? More efficiently and more accurately. I've been trying to extract names of politicians from all of my stories to try to create an automatically updating spreadsheet that converts into a map of how often each politician is mentioned in the New York Focus' reporting. I would want to just pull the data of the people who are mentioned in the stories, with the jurisdictions of where the politicians within that list serve. This would be used to see how often the Focus is covering various jurisdictions across New York State. I'm not sure if I would want to normalize the data based on population because who's to say whether people in less densely populated areas don't deserve as much coverage as people in very densely populated areas. I think this code is the solution to all of my individual project problems.