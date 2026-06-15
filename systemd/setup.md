# Raspberry Pi Setup

## Reload systemd

```bash
sudo systemctl daemon-reexec
sudo systemctl daemon-reload
```

## Enable services

```bash
sudo systemctl enable rfcomm-glove.service
sudo systemctl enable gesture-glove.service
```

## Start services

```bash
sudo systemctl start rfcomm-glove.service
sudo systemctl start gesture-glove.service
```

## Add required permissions

```bash
sudo usermod -aG bluetooth pi
sudo usermod -aG dialout pi
sudo usermod -aG i2c pi
```

## Reboot

```bash
sudo reboot
```

## View logs

```bash
journalctl -u gesture-glove.service -f
```