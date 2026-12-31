

require('dotenv').config();

const express = require('express');

const line = require('@line/bot-sdk');

const app = express();

const config = {

  channelAccessToken: process.env.LINE_CHANNEL_ACCESS_TOKEN,

  channelSecret: process.env.LINE_CHANNEL_SECRET

};

const client = new line.messagingApi.MessagingApiClient({

  channelAccessToken: config.channelAccessToken

});

// LINEからのWebhookを受信

app.post('/webhook', line.middleware(config), async (req, res) => {

  try {

    const events = req.body.events || [];

    await Promise.all(

      events.map(async (event) => {

        if (

          event.type === 'message' &&

          event.message.type === 'text'

        ) {

          const text = event.message.text;

          let reply = 'メッセージを受信しました！';

          if (text.includes('こんにちは')) {

            reply = 'こんにちは！𝚝𝚎𝚜𝚝です。';

          } else if (text.includes('ありがとう')) {

            reply = 'どういたしまして！';

          } else if (text.includes('名前')) {

            reply = 'Bot名は𝚝𝚎𝚜𝚝です。';

          }

          await client.replyMessage({

            replyToken: event.replyToken,

            messages: [

              {

                type: 'text',

                text: reply

              }

            ]

          });

        }

      })

    );

    res.status(200).send('OK');

  } catch (error) {

    console.error('Webhook error:', error);

    res.status(500).send('Error');

  }

});

const port = process.env.PORT || 3000;

app.listen(port, () => {

  console.log(`𝚝𝚎𝚜𝚝 Bot started on port ${port}`);

});