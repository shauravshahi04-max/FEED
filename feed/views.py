from django.shortcuts import render
from django.http import JsonResponse
from feed.models import Feed
import json


# Create your views here.
def get_feeds(request):
    """
    
    SQL QUERY
    SELECT * FROM feed_feed;
    SELECT * FROM feed_feed where id=1;
    
    """
    feeds = Feed.objects.all()
    # particular data fetch
    # Feed.objects.get(id=1) --> single data
    # Feed.objects.filter(title = 'abc') --> multiple daata

    # print(feeds)

    # serialization
    feeds_data = []
    for feed in feeds:
        data_dictionary = {
            "title": feed.title,
            "description": feed.description,
            "uploade": feed.uploader,
        }
        feeds_data.append(data_dictionary)
    return JsonResponse(feeds_data, safe=False)
