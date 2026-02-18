###############################################################################
##  `constants.py`                                                           ##
##                                                                           ##
##  Purpose: Holds hardcoded messages for use in notification scripts        ##
###############################################################################


OCTOPUS_EMOJI = ":octopus:"

# NOTICE_STREAM_ID = "test-bot" 
# NOTICE_SUBJECT = "pronoun-proofer" 

NOTICE_STREAM_ID = "🧑‍💻 current batches" # channel (e.g. checkins)
NOTICE_SUBJECT = "Pronoun Proofer Bot" # topic (e.g. FirstName LastName)

NEWLINE = "\n"
NEWLINE_GAP = f"{NEWLINE}{NEWLINE}"
NEWLINE_SEPARATOR = f"{NEWLINE}—{NEWLINE}"
FULL_LINE_SEPARATOR = f"{NEWLINE}---{NEWLINE}"

HEADER = "###"

BOT_CREATOR_TAG = "@**Adrien Lynch (he/they) (S2'25)**"
PRONOUN_BOT_TAG = "@**Pronoun Proofer**"


SPACY_OVERVIEW_URL = "https://explosion.ai/blog/coref"
SPACY_LINK_MARKDOWN = f"[coreference model]({SPACY_OVERVIEW_URL})"

GITHUB_REPO_URL = "https://github.com/aadriien/pronoun-proofer"
GITHUB_LINK_MARKDOWN = f"[work in progress]({GITHUB_REPO_URL})"

GITHUB_ISSUE_URL = f"{GITHUB_REPO_URL}/issues"
GITHUB_ISSUE_MARKDOWN = f"[open an issue]({GITHUB_ISSUE_URL})"

GITHUB_PR_URL = f"{GITHUB_REPO_URL}/pulls"
GITHUB_PR_MARKDOWN = f"[submit a PR]({GITHUB_PR_URL})"

GITHUB_README_URL = f"{GITHUB_REPO_URL}/blob/main/README.md"
GITHUB_README_MARKDOWN = f"[project README here]({GITHUB_REPO_URL})"

PERSONAL_SITE_URL = "https://helloadrien.dev"
PRESENTATIONS_MARKDOWN = f"[Presentations tab]({PERSONAL_SITE_URL})"

HEAP_CLUSTER_URL = "https://www.recurse.com/blog/126-heap-sponsors-rc-community-cluster"
HEAP_CLUSTER_MARKDOWN = f"[RC's Heap Community Cluster]({HEAP_CLUSTER_URL})"

RC_DIRECTORY_URL = "https://www.recurse.com/directory"
RC_DIRECTORY_MARKDOWN = f"[the RC Directory]({RC_DIRECTORY_URL})"

RC_CONDUCT_URL = "https://www.recurse.com/code-of-conduct"
RC_CONDUCT_MARKDOWN = f"[a safe environment]({RC_CONDUCT_URL})"

ZOOM_INSTRUCTIONS_URL = "https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0066454"
ZOOM_INSTRUCTIONS_MARKDOWN = f"[instructions here]({ZOOM_INSTRUCTIONS_URL})"

PRONOUNS_102_URL = "https://kconrod.medium.com/pronouns-102-how-to-stop-messing-up-pronouns-9bd66911118"
PRONOUNS_102_MARKDOWN = f"[With a little repetition]({PRONOUNS_102_URL})"

CATCH_MISTAKES_URL = "https://medium.com/matthews-place/how-to-use-pronouns-and-correct-somebody-if-they-use-yours-wrong-55aa4eabaed8"
CATCH_MISTAKES_MARKDOWN = f"[explicitly and respectfully point it out]({CATCH_MISTAKES_URL})"


TESTING_BOT_DISCLAIMER = (
    f"{NEWLINE_SEPARATOR}"
    f"**Note from the creator:** This bot is using spaCy's experimental " 
    f"{SPACY_LINK_MARKDOWN} (NLP) to detect pronoun references in a given "
    f"text and generate corresponding clusters. "
    f"It's still a {GITHUB_LINK_MARKDOWN}, so please reach out to "
    f"{BOT_CREATOR_TAG} if you notice any bugs or have questions!"
)


BOT_INTRO = (
    f"Hey there, and welcome to a new batch at RC! "
    f"{NEWLINE_GAP}"
    f"I'm the {PRONOUN_BOT_TAG}, a friendly Zulip bot designed to enhance "
    f"the community experience by helping people use pronouns correctly. "
    f"I run 24/7 on {HEAP_CLUSTER_MARKDOWN}, and you can find me in every "
    f"public channel {OCTOPUS_EMOJI}" 
)

BOT_OVERVIEW = (
    f"For any text where a person is mentioned, my goal is to check that "
    f"the pronouns used to refer to that person match their preferences. "
    f"I do this **privately** and **constructively**—you'll never see me "
    f"punishing, shaming, or embarrassing someone for making a mistake."
    f"{NEWLINE_GAP}"
    f"I use spaCy's {SPACY_LINK_MARKDOWN} (NLP) to generate clusters of words "
    f"that refer to the same entity. This helps me map pronouns to people!"
    f"{NEWLINE_GAP}"
    f"I do my best to process language accurately, and there are a few tricks "
    f"I use to check my work. That said, I'm non-deterministic by nature, and I'm "
    f"also a product of the data that trained me, so sometimes I get it wrong. "
    f"If you notice a bug, please reach out to {BOT_CREATOR_TAG} and/or "
    f"{GITHUB_ISSUE_MARKDOWN} on GitHub!"
)


HOW_BOT_WORKS = (
    f"{HEADER} How does the bot work?"
    f"{NEWLINE_GAP}"
    f"See the presentation that was given on Oct 31, 2025 ({PRESENTATIONS_MARKDOWN} > "
    f"*\"Pronoun Proofer's Superpower: Coreference In NLP\"*) for further context!" 
    f"{NEWLINE_GAP}"
    f"There is also an older presentation from Aug 14, 2025 entitled "
    f"*\"New RC Zulip Bot! Making Pronoun Proofer In A Day\"* (same link)."
    f"{NEWLINE_GAP}"
    f"You can also check out the {GITHUB_README_MARKDOWN}."
)

WHERE_FIND_PRONOUNS = (
    f"{HEADER} Where can I find someone's pronouns?"
    f"{NEWLINE_GAP}"
    f"Great question! Most people specify their pronouns in their Zulip "
    f"profile—these pronouns are then reflected in their Zulip name tag. "
    f"You can also find the pronouns for a given person in {RC_DIRECTORY_MARKDOWN}." 
    f"{NEWLINE_GAP}"
    f"Many folks will also indicate pronouns in their Zoom handle ({ZOOM_INSTRUCTIONS_MARKDOWN})."
    f"{NEWLINE_GAP}"
    f"If at any point you're unsure of someone's pronouns or would like "
    f"to update your own info, feel free to reach out to faculty!" 
)

BOT_SENT_DM = (
    f"{HEADER} The Zulip bot sent me a DM—what do I do?"
    f"{NEWLINE_GAP}"
    f"No need to panic! This is light nudge for you to revisit a message you wrote."
    f"{NEWLINE_GAP}"
    f"1. Read the DM to see what was flagged"
    f"{NEWLINE}"
    f"2. Click the link to review the original message"
    f"{NEWLINE}"
    f"3. If the pronouns are indeed wrong, edit your message to fix them"
    f"{NEWLINE}"
    f"4. If the pronouns are correct (bot made a mistake), report the bug to Adrien"
)

MESSED_UP_PRONOUNS = (
    f"{HEADER} I messed up someone's pronouns verbally—what do I do?"
    f"{NEWLINE_GAP}"
    f"Mistakes happen! But it's still our responsibility to learn from "
    f"them and do better. Here are some guidelines:"
    f"{NEWLINE_GAP}"
    f"* Quickly catch it and correct it, e.g. *\"She — sorry, they\"*"
    f"{NEWLINE}"
    f"* Don't make it about yourself, and don't turn it into a huge thing"
    f"{NEWLINE}"
    f"* Make a conscious effort to get it right going forward"
    f"{NEWLINE_GAP}"
    f"If you find yourself repeating the same mistake, or otherwise feeling "
    f"defensive, take a moment to reflect on why that might be."
    f"{NEWLINE_GAP}"
    f"Are you viewing this person in a way that doesn't reflect how they "
    f"see themselves? Can you take time on your own to practice using "
    f"their pronouns correctly?"
    f"{NEWLINE_GAP}"
    f"{PRONOUNS_102_MARKDOWN}, you can get it right!"
)

USED_WRONG_PRONOUNS = (
    f"{HEADER} Someone else used the wrong pronouns—what do I do?"
    f"{NEWLINE_GAP}"
    f"It's tough when you hear / see the wrong pronouns being used for "
    f"another person. It's tougher to know how to respond in that scenario."
    f"{NEWLINE_GAP}"
    f"If you are open to doing so, it's great to {CATCH_MISTAKES_MARKDOWN} "
    "in the moment, e.g. *\"${Name} actually uses ${pronoun} pronouns\"*."
    f"{NEWLINE_GAP}"
    f"^^ However, it's worth noting that, depending on the safety of the "
    f"environment, some people may not feel comfortable with their pronouns "
    f"being corrected publicly."
    f"{NEWLINE_GAP}"
    f"RC should absolutely be {RC_CONDUCT_MARKDOWN} for everyone in the community, "
    f"but if you are uncertain about someone's preferences / comfort level with this, "
    f"you can clarify the question with them directly. In any case, you can also "
    f"reach out to the person who made the mistake 1:1 to let them know."
    f"{NEWLINE_GAP}"
    f"Sometimes it's also nice to privately reach out to the person who was "
    f"misgendered to check in, "
    "e.g. *\"Hey ${Name}, I noticed folks weren't using the right pronouns "
    "for you during ${event}. Just wanted to check in and see how you're doing. "
    "It sucks that that happened and I'm here if you want to talk.\"*"
    f"{NEWLINE_GAP}"
    f"^^ This may vary depending on your relationship with the person, but it's "
    f"often a good way of letting someone know that you see them. Being misgendered "
    f"sucks, and it's especially isolating when nobody appears to notice."
    f"{NEWLINE_GAP}"
    f"Let people know you care about them by showing up and being a resource."
)

HELP_WITH_PROJECT = (
    f"{HEADER} Can I help with this project?"
    f"{NEWLINE_GAP}"
    f"Sure! I'm always open to ideas and refinements, so feel free to reach out "
    f"to me through Zulip. Just send a DM to {BOT_CREATOR_TAG} :)"
    f"{NEWLINE_GAP}"
    f"You're also welcome to {GITHUB_PR_MARKDOWN} at any time!"
)

BOT_SPOILER_CONTENT = (
    f"```spoiler Want to learn more? Click here for FAQs!"
    f"{NEWLINE_GAP}"
    f"{HOW_BOT_WORKS}"
    f"{FULL_LINE_SEPARATOR}"
    f"{WHERE_FIND_PRONOUNS}"
    f"{FULL_LINE_SEPARATOR}"
    f"{BOT_SENT_DM}"
    f"{FULL_LINE_SEPARATOR}"
    f"{MESSED_UP_PRONOUNS}"
    f"{FULL_LINE_SEPARATOR}"
    f"{USED_WRONG_PRONOUNS}"
    f"{FULL_LINE_SEPARATOR}"
    f"{HELP_WITH_PROJECT}"
    f"{NEWLINE_GAP}"
    f"```"
)


FULL_INTRODUCTORY_MESSAGE = (
    f"{BOT_INTRO}"
    f"{NEWLINE_GAP}"
    f"{BOT_OVERVIEW}"
    f"{NEWLINE_GAP}"
    f"{BOT_SPOILER_CONTENT}"
)



