from abc import ABC, abstractmethod

class ReviewObserver(ABC):
    @abstractmethod
    def update(self, media_id, reviewer_id, rating):
        pass

class NotificationObserver(ReviewObserver):
    def __init__(self, notification_service):
        self.notification_service = notification_service

    def update(self, media_id, reviewer_id, rating):
        self.notification_service.notify_favorite_users(media_id, reviewer_id, rating)

class ReviewSubject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self, media_id, reviewer_id, rating):
        for observer in self._observers:
            observer.update(media_id, reviewer_id, rating)