# Camera

The camera app is `omacam`, built on `libcamera`. Image processing (SoftISP) runs on either the CPU or GPU.

Never take a photo, video, or audio recording to test. Ask the user to open the camera and describe what they see.

## Look (read-only)

```bash
pacman -Q omacam libcamera libcamera-ipa omamobile-device-sm8150-oneplus
omacam --list                                                    # lists cameras without opening a stream
systemctl --user show-environment | grep -E 'SOFTISP|OMACAM'
journalctl --user -b -t omacam --since '-15 min' --no-pager | tail -30
sudo journalctl -b -k --no-pager | grep -iE 'imx586|imx471|cci|camss|lc898' | tail -20
ls /etc/libcamera/ipa/simple 2>/dev/null || true
cat ~/.config/omacam/settings.toml 2>/dev/null || true
```

## CPU vs GPU processing

`LIBCAMERA_SOFTISP_MODE` (`cpu` or `gpu`) is configured in `/usr/lib/environment.d/50-omamobile-sm8150-gpu.conf`
and read at login. To test a single launch without changing system files, the user can run
`LIBCAMERA_SOFTISP_MODE=cpu omacam` (or `gpu`). If preview turns pink/striped or kernel logs show GPU faults,
switch back to `cpu` and file an issue. `OMACAM_DISPLAY=memory` is the expected default (`dmabuf` may stay blank).

## Flash and video light

Check whether torch/flash LEDs are exposed by the running kernel:

```bash
ls /sys/class/leds | grep white || true
grep . /sys/class/leds/white:*/{brightness,flash_fault} 2>/dev/null || true
systemctl --user list-units 'run-*'
journalctl --user -b -t omacam | grep -iE 'flash|light' | tail
```

If no `white:*` LED exists, the running kernel does not expose the flash LED yet (not an app fault). If the torch
LED stays stuck on after closing `omacam`, turn it off:

```bash
for l in white:torch white:flash; do
  [ -e "/sys/class/leds/$l" ] && systemd-run --user --wait -q brightnessctl -q --device="$l" set 0
done
```

## Common faults

| Symptom | Likely cause | What to do |
|---|---|---|
| "No camera" or one sensor missing | Sensor probe failed at boot (`failed to find sensor` in kernel log) | Reboot (with user confirmation) |
| Black preview | Another app/tab holds camera, or permission denied | Close other camera apps/tabs and reopen `omacam` |
| Rear camera fixed focus (sharp near, blurry far) | Running kernel lacks focus-motor driver | Kernel feature; report with kernel version |
| Night/HDR dark or grainy | Known burst gain limitation | Check `omacam` version; report lighting and mode |
| Choppy video | High resolution CPU/ISP load | Lower `video_resolution` in `omacam` settings |
| App fails to start after update | `libcamera` and `omacam` versions mismatched | Compare `pacman -Q` output; see [updates](updates.md) |

Restart by closing and reopening `omacam`. Only roll back `omacam` alone if `libcamera` did not change.
