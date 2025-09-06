from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
from workflow.state import InputState

def get_video_id(url:str):
    query = urlparse(url)
    return parse_qs(query.query).get('v',[None])[0]

def fetch_transcript_node(state:InputState):
    video_id = get_video_id(state["youtube_url"])

    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.list(video_id)
        transcript = transcript_list.find_transcript(['en'])
        transcript_data=transcript.fetch()

        transcript_text = " ".join([entry.text for entry in transcript_data])
        state['transcript'] = transcript_text

    except:
        state['transcript']="No english transcript"
    return state
