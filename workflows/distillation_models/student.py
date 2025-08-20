from transformers import AutoModelForCausalLM,BitsAndBytesConfig
from openai import OpenAI
from google.colab import userdata
import os 


#Calling the LLM
client = OpenAI(   
    base_url="https://router.huggingface.co/v1",
    api_key= os.getenv("HF_TOKEN")
)


student_model_name = 'Qwen/Qwen3-7b'
quantization_config = BitsAndBytesConfig(load_in_8bit=True)





