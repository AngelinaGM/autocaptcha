# import json
# from openai import OpenAI
# from pathlib import Path

# PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "autocaptcha.txt"
# INPUT_PATH = Path(__file__).parent.parent / "image" / "example-inputdata.json"


# def load_system_prompt() -> str:
#     return PROMPT_PATH.read_text(encoding="utf-8")

# with open(INPUT_PATH, "r", encoding="utf-8") as file:
#     input_data = json.load(file)

# def main():
#     # Загружаем переменные окружения из .env
#     load_dotenv()

#     # Создаем клиента OpenAI
#     client = OpenAI()
#     system_prompt = load_system_prompt()

#     print("Hello from autocaptcha! Type 'exit' to quit.")

#     # Читаем сообщение пользователя
#     user_message = "Describe what is shown in all images. Analyze each image separately. Return the results for image with description equals " + input_data["task"]
#     # command = user_message.lower()
#     # if command in {"exit", "quit", "выход"}:
#     #     print("Goodbye!")
#     #     break
#     # if not user_message:
#     #     continue

# # genearate content 
#     content = [
#         {
#             "type": "input_text",
#             "text": user_message
#             # "text": "Describe what is shown in all images. Analyze each image separately. Return the result for every image with its corresponding ID."
#         }
#     ]

#     for item in input_data["captcha"]:
#         content.append({
#             "type": "input_text",
#             "text": f"Image ID: {item['id']}"
#         })
#         content.append({
#             "type": "input_image",
#             "image_url": item['image']
#         })


#     # Отправляем сообщение модели
#     request = {
#         "model": "gpt-6.2-sol",
#         "instructions": system_prompt,
#         "input": [
#             {
#                 "role": "user",
#                 "content": content
#             }
#         ],
#         "text": {
#             "format": {
#                 "type": "json_schema",
#                 "name": "image_analysis",
#                 "strict": True,
#                 "schema": {
#                     "type": "object",
#                     "properties": {
#                         "results": {
#                             "type": "array",
#                             "items": {
#                                 "type": "object",
#                                 "properties": {
#                                     "image_id": {
#                                         "type": "string"
#                                     },
#                                     "description": {
#                                         "type": "string"
#                                     }
#                                 },
#                                 "required": ["image_id", "description"],
#                                 "additionalProperties": False
#                             }
#                         }
#                     },
#                     "required": ["results"],
#                     "additionalProperties": False
#                 }
#             }
#         }
#     }
#     # if last_response_id is not None:
#     #     request["previous_response_id"] = last_response_id


#     response = client.responses.create(**request)

#     # response = await handle_tool_calls(
#     #     response,
#     #     client,
#     #     system_prompt
#     # )
#     # last_response_id = response.id

#     print(f"\nAssistant:\n{response.output_text}")

# if __name__ == "__main__":
#     main()

from dotenv import load_dotenv
from fastapi import FastAPI
from captcha_service.api.routes import router

load_dotenv()

app = FastAPI(
    title="Captcha Service",
    version="1.0.0"
)

app.include_router(router, prefix="/api/v1")