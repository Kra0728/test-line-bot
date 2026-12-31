import os
from flask import Flask, request, abort

from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import (
    Configuration,
    ApiClient,
    MessagingApi,
    ReplyMessageRequest,
    TextMessage,
)
from linebot.v3.webhooks import MessageEvent, TextMessageContent

app = Flask(__name__)

channel_secret = os.getenv("LINE_CHANNEL_SECRET", "")
channel_access_token = os.getenv("LINE_CHANNEL_ACCESS_TOKEN", "")

handler = WebhookHandler(channel_secret)
configuration = Configuration(access_token=channel_access_token)


@app.get("/")
def home():
    return "Python LINE Bot is running!"


@app.post("/callback")
def callback():
    if not channel_secret or not channel_access_token:
        abort(500)

    signature = request.headers.get("X-Line-Signature", "")
    body = request.get_data(as_text=True)

    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)

    return "OK"


@handler.add(MessageEvent, message=TextMessageContent)
def handle_message(event):
    received = event.message.text

    if received == "こんにちは":
        reply = "こんにちは！メッセージありがとう！"
    elif received == "ありがとう":
        reply = "どういたしまして！"
    elif received == "名前":
        reply = "テスト用Python Botです！"
    else:
        reply = f"メッセージを受信しました！内容：{received}"

    with ApiClient(configuration) as api_client:
        api = MessagingApi(api_client)
        api.reply_message(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=reply)]
            )
        )
