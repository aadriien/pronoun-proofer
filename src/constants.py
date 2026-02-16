###############################################################################
##  `constants.py`                                                           ##
##                                                                           ##
##  Purpose: Holds hardcoded messages for use in notification scripts        ##
###############################################################################


BOT_CREATOR_TAG = "@**Adrien Lynch (he/they) (S2'25)**"

SPACY_OVERVIEW_URL = "https://explosion.ai/blog/coref"
SPACY_LINK_MARKDOWN = f"[coreference model]({SPACY_OVERVIEW_URL})"

GITHUB_REPO_URL = "https://github.com/aadriien/pronoun-proofer"
GITHUB_LINK_MARKDOWN = f"[work in progress]({GITHUB_REPO_URL})"

TESTING_BOT_DISCLAIMER = [
    f"\n—\n"
    f"**Note from the creator:** This bot is using spaCy's experimental " 
    f"{SPACY_LINK_MARKDOWN} (NLP) to detect pronoun references in a given "
    f"text and generate corresponding clusters. "
    f"It's still a {GITHUB_LINK_MARKDOWN}, so please reach out to "
    f"{BOT_CREATOR_TAG} if you notice any bugs or have questions!"
]

