# Deploy project
These commands will allow you to deploy the project so that the applications launch when the Raspberry Pi starts up.

0) Move the services to systemd

Navigate to the deployment folder.

```bash
sudo cp raspberrypi/api.service raspberrypi/telegram.service /etc/systemd/system/
sudo cp waveshare_screen/activate-lcd.service waveshare_screen/pygame_screen.service waveshare_screen/image_screen.service /etc/systemd/system/
```

1) Install requirements
```bash
sudo systemctl daemon-reload
```

2) Service activation
```bash
sudo systemctl enable api
sudo systemctl enable telegram
sudo systemctl enable activate-lcd
# sudo systemctl enable image_screen
sudo systemctl enable pygame_screen
```

3) Service starting
```bash
sudo systemctl start api
sudo systemctl start telegram
sudo systemctl start activate-lcd
# sudo systemctl start image_screen
sudo systemctl start pygame_screen
```

4) Service stopping
```bash
sudo systemctl stop api
sudo systemctl stop telegram
sudo systemctl stop activate-lcd
# sudo systemctl stop image_screen
sudo systemctl stop pygame_screen
```

5) Service disable
```bash
sudo systemctl disable api
sudo systemctl disable telegram
sudo systemctl disable activate-lcd
# sudo systemctl disable image_screen
sudo systemctl disable pygame_screen
```

6) Check status
```bash
systemctl status api
systemctl status telegram
systemctl status activate-lcd
# systemctl status image_screen
systemctl status pygame_screen
```
7) Check logs
```bash
journalctl -u api -f
journalctl -u telegram -f
journalctl -u activate-lcd -f
journalctl -u image_screen -f
journalctl -u pygame_screen -f
```

8) Allows sudo for certain commands
```bash
sudo visudo -f /etc/sudoers.d/waveshare-fbi
```
Add these lines to the file
```bash
paul ALL=(root) NOPASSWD: /usr/bin/pkill fbi
paul ALL=(root) NOPASSWD: /usr/bin/fbi -T 1 -d /dev/fb1 -a -noverbose *
```