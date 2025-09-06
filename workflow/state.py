from typing_extensions import TypedDict

class InputState(TypedDict):
    youtube_url:str

class OutputState(TypedDict):
    summary:str

class OverallState(TypedDict):
    youtube_url:str
    summary:str
    transcript:str