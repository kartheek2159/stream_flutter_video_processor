from pydantic_settings import BaseSettings  
from dotenv import load_dotenv

load_dotenv()

class SecretKeys(BaseSettings):
    REGION_NAME:str=""
    AWS_SQS_VIDEO_PROCESSING:str=""
    AWS_TRANSCODER_CLUSTER:str=""
    AWS_TRANSCODER_TASK_DEF:str=""
    AWS_TASK_LAUNCH_TYPE:str=""
    AWS_ACCESS_KEY_ID:str=""
    AWS_SECRET_ACCESS_KEY:str=""
    S3_PROCESSED_VIDEOS_BUCKET:str=""
    BACKEND_URL:str=""

