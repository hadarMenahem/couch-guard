# Everyday commands

## Laptop (PowerShell)

Go to the project:

    cd C:\Users\hadar\couch-guard

Run the detector:

    C:\Users\hadar\AppData\Local\Programs\Python\Python313\python.exe MobileNet.py

Connect to the Pi:

    ssh hadarpi@res-pi.local

Copy photos from the Pi (change 29 to the day; the dog-away folder must exist):

    scp "hadarpi@res-pi.local:couch-guard/captures/away_29*.jpg" dog-away

## Pi (after ssh)

Record a photo every 30 s for 4 hours:

    nohup rpicam-still -n -t 14400000 --timelapse 30000 --width 640 --height 480 -o ~/couch-guard/captures/away_$(date +%d%H%M)_%04d.jpg > /dev/null 2>&1 &

Is it running?

    pgrep -a rpicam

Stop it:

    pkill rpicam-still

Turn off the Pi:

    sudo shutdown now
