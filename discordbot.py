import discord
from discord.ext import commands
import random
import os
from dotenv import load_dotenv  # .envを読み込むために追加

# .envファイルから環境変数を読み込む
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    # メッセージの送信者がボット自身の場合は何もしない
    if message.author == bot.user:
        return

    # --- 投票検知 & スレッド作成機能 (全チャンネル対象) ---
    if message.poll:
        try:
            # 投票のタイトルをスレッド名にする
            thread_name = f"討論: {message.poll.question}"
            # スレッドを作成
            await message.create_thread(name=thread_name, auto_archive_duration=1440)
        except Exception as e:
            # 権限がないチャンネルなどで失敗した場合のログ
            print(f"スレッド作成失敗: {e}")

    # --- メッセージ反応機能 ---
    if message.content == "まっぴー":
        await message.channel.send("どなたですか？")
    
    if message.content == "もえ":
        await message.channel.send("なーに？♡")

    if message.content == "自己紹介":
        await message.channel.send("私は永遠の17歳！それ以外の設定はまだないから後にご期待★")

    if message.content == "おみくじ":
        omikuji = [
            "大吉「すべてが順調に進む絶好調の一日！新しいことに挑戦するには今がチャンス。笑顔と感謝を忘れずに行動すれば、周囲からの信頼も高まります。」",
            "中吉「良い流れが来ています。焦らず、着実に進めば結果はついてきます。人との縁を大切にしましょう。」",
            "小吉「少しずつ良い兆しが見えてきています。小さな幸せに気づくことで、運気もさらにアップ！」",
            "吉「平穏な一日。無理せずマイペースで過ごすのが吉。落ち着いた行動が好結果をもたらします。」",
            "凶「今日は慎重に行動することが大切です。焦らず、一歩ずつ。ピンチはチャンスの種。無理をせず、心を整えましょう。」"
        ]
        result = random.choice(omikuji)
        await message.channel.send(result)

    # 他のコマンド(!helloなど)を有効にする
    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    await ctx.send("こんにちは！")

# トークンを入れて実行
if TOKEN:
    bot.run(TOKEN)
else:
    print("エラー: DISCORD_TOKEN が設定されていません。")