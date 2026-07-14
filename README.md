Install require Python modules.\
pip install playwright yt-dlp\
python -m playwright install chromium\
donalos all the Reels using playwright this will open a browser session askuser to login.\ 
Then scroll all the reel and captur the url in the reel_urls.txt file.\
python collect_reels.py "https://www.facebook.com/profile.php?id=61569814862651&sk=reels_tab" -o reel_urls.txt\
one we ahve the list of all the reels now we download the reel using the yt-dlp program.\
python download_all_reels.py reel_urls.txt -o D:\Work\FaceboodDownloader\Download --delay 5\
The folder D:\Work\FaceboodDownloader\Download will have all the downloaded Reels.\
