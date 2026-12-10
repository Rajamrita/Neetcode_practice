import heapq
from collections import defaultdict
from typing import List


class Twitter:

    def __init__(self):
        self.count = 0
        self.tweetMap = defaultdict(list)  # userId -> list of [count, tweetId]
        self.followMap = defaultdict(set)  # followerId -> set of followeeId

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.count, tweetId])
        self.count -= 1  # Decrement so smaller numbers = more recent

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []

        # Include the user's own tweets alongside everyone they follow
        self.followMap[userId].add(userId)

        for followeeId in self.followMap[userId]:
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId]) - 1
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])

        while minHeap and len(res) < 10:
            count, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            if index >= 0:
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # Guard against unfollowing self or someone not followed
        if followeeId != followerId:
            self.followMap[followerId].discard(followeeId)


if __name__ == "__main__":
    twitter = Twitter()

    # User 1 posts tweet 5
    twitter.postTweet(1, 5)
    print("Feed 1 after tweet 5:", twitter.getNewsFeed(1))  # [5]

    # User 1 follows User 2; User 2 posts tweet 6
    twitter.follow(1, 2)
    twitter.postTweet(2, 6)
    print("Feed 1 with User 2:", twitter.getNewsFeed(1))  # [6, 5]

    # User 1 unfollows User 2
    twitter.unfollow(1, 2)
    print("Feed 1 after unfollow:", twitter.getNewsFeed(1))  # [5]