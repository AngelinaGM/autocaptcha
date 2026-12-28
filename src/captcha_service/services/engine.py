import json
from dotenv import load_dotenv
from openai import OpenAI
from pathlib import Path


def captcha_resolution(payload: dict[str, any]):
    # Загружаем переменные окружения из .env
    load_dotenv()
    client = OpenAI()

    user_message = "Describe what is shown in all images. Analyze each image separately. Don't change id for the image. Return the results for image with description equals " + payload["task"]

    content = [
        {
            "type": "input_text",
            "text": user_message
            # "text": "Describe what is shown in all images. Analyze each image separately. Return the result for every image with its corresponding ID."
        }
    ]

    for item in payload["captcha"]:
        content.append({
            "type": "input_text",
            "text": f"Image ID: {item['id']}"
        })
        content.append({
            "type": "input_image",
            "image_url": item['image']
        })

    # Отправляем сообщение модели
    request = {
        "model": "gpt-6.2-sol",
        "input": [
            {
                "role": "user",
                "content": content
            }
        ],
        "text": {
            "format": {
                "type": "json_schema",
                "name": "image_analysis",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "results": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "image_id": {
                                        "type": "string"
                                    },
                                    "description": {
                                        "type": "string"
                                    }
                                },
                                "required": ["image_id", "description"],
                                "additionalProperties": False
                            }
                        }
                    },
                    "required": ["results"],
                    "additionalProperties": False
                }
            }
        }
    }

    response = client.responses.create(**request)

    print(f"\nAssistant:\n{response.output_text}")    

    return response.output_text