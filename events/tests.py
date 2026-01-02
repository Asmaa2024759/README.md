# events/tests.py
from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from .models import Event

class EventModelTest(TestCase):
    """Test cases for Event model"""

    def test_event_creation(self):
        """Test event is created successfully"""
        event = Event.objects.create(
            title='Test Event',
            description='Test Description',
            location='Test Location',
            start_date=timezone.now() + timedelta(days=1),
            end_date=timezone.now() + timedelta(days=2),
            max_attendees=50,
            category='conference'
        )
        self.assertEqual(event.title, 'Test Event')
        self.assertEqual(event.category, 'conference')
        self.assertTrue(event.is_upcoming)

    def test_event_str(self):
        """Test event string representation"""
        event = Event.objects.create(
            title='Test Event',
            description='Test',
            location='Location',
            start_date=timezone.now() + timedelta(days=1),
            end_date=timezone.now() + timedelta(days=2)
        )
        self.assertEqual(str(event), 'Test Event')

    def test_is_upcoming_property(self):
        """Test is_upcoming property"""
        future_event = Event.objects.create(
            title='Future Event',
            description='Future',
            location='Location',
            start_date=timezone.now() + timedelta(days=5),
            end_date=timezone.now() + timedelta(days=6)
        )
        self.assertTrue(future_event.is_upcoming)

    def test_is_past_property(self):
        """Test is_past property"""
        past_event = Event.objects.create(
            title='Past Event',
            description='Past',
            location='Location',
            start_date=timezone.now() - timedelta(days=2),
            end_date=timezone.now() - timedelta(days=1)
        )
        self.assertTrue(past_event.is_past)

    def test_is_ongoing_property(self):
        """Test is_ongoing property"""
        ongoing_event = Event.objects.create(
            title='Ongoing Event',
            description='Ongoing',
            location='Location',
            start_date=timezone.now() - timedelta(hours=1),
            end_date=timezone.now() + timedelta(hours=1)
        )
        self.assertTrue(ongoing_event.is_ongoing)