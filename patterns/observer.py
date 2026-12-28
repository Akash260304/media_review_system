
class ReviewObserver:

    def update(self, media_id, reviewer_id, rating):
        raise NotImplementedError


class NotificationObserver(ReviewObserver):

    def __init__(self, notification_service):
        self.notification_service = notification_service

    def update(self, media_id, reviewer_id, rating):

        self.notification_service.notify_favorite_users(
            media_id,
            reviewer_id,
            rating
        )


class ReviewSubject:

    def __init__(self):
        self.observers = []

    def attach(self, observer):
        self.observers.append(observer)

    def notify(self, media_id, reviewer_id, rating):

        for observer in self.observers:
            observer.update(media_id, reviewer_id, rating)
