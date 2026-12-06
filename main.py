from yandex_music import Client, DeviceCode


def on_code(code: DeviceCode) -> None:
    print(f'Откройте {code.verification_url} и введите код: {code.user_code}')
    print(f'Код действителен {code.expires_in} секунд')


client = Client()
token = client.device_auth(on_code=on_code)

print(f'access_token:  {token.access_token}')
print(f'refresh_token: {token.refresh_token}')
print(f'expires_in:    {token.expires_in} сек')

_ = client.init()
assert client.me is not None
assert client.me.account is not None
print(f'Здравствуйте, {client.me.account.login}!')

client = Client(token.access_token).init()
tracks_data = client.users_likes_tracks().fetch_tracks()

with open("tracklist.txt", 'w', encoding='utf-8') as f:
    for i in tracks_data:
        print(f"{', '.join(i['artists'][o]['name'] for o in range(len(i['artists'])))} - {i['title']}", file=f)