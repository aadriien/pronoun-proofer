###############################################################################
##  `intro.py`                                                               ##
##                                                                           ##
##  Purpose: Sends out an introductory message in Zulip on a cadence         ##
###############################################################################


from src.logger import log_section_start, log_section_end
from src.constants import NOTICE_STREAM_ID, NOTICE_SUBJECT, FULL_INTRODUCTORY_MESSAGE


def send_introduction(client):
    log_section_start("SENDING INTRODUCTORY MESSAGE TO ZULIP")

    # Send message to channel (stream_id)
    client.send_message({
        "type": "stream",
        "to": NOTICE_STREAM_ID,
        "topic": NOTICE_SUBJECT,
        "content": FULL_INTRODUCTORY_MESSAGE
    })

    log_section_end("SENDING INTRODUCTORY MESSAGE TO ZULIP")


