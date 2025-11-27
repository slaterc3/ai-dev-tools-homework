from django.test import TestCase
from django.urls import reverse
from .models import Todo


class TodoModelTest(TestCase):
    def test_todo_creation(self):
        """Test creating a todo item"""
        todo = Todo.objects.create(
            title='Test Todo',
            description='This is a test todo'
        )
        self.assertEqual(todo.title, 'Test Todo')
        self.assertEqual(todo.description, 'This is a test todo')
        self.assertFalse(todo.completed)
        self.assertIsNotNone(todo.created_at)

    def test_todo_str(self):
        """Test string representation of todo"""
        todo = Todo.objects.create(title='Test Todo')
        self.assertEqual(str(todo), 'Test Todo')

    def test_todo_completion(self):
        """Test marking todo as completed"""
        todo = Todo.objects.create(title='Test Todo')
        self.assertFalse(todo.completed)
        todo.completed = True
        todo.save()
        self.assertTrue(todo.completed)


class TodoViewTest(TestCase):
    def setUp(self):
        """Set up test data"""
        self.todo = Todo.objects.create(
            title='Test Todo',
            description='Test Description'
        )

    def test_todo_list_view(self):
        """Test todo list view"""
        response = self.client.get(reverse('todo:todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Todo')

    def test_todo_detail_view(self):
        """Test todo detail view"""
        response = self.client.get(reverse('todo:todo_detail', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Todo')
        self.assertContains(response, 'Test Description')

    def test_todo_create_view(self):
        """Test todo create view"""
        response = self.client.get(reverse('todo:todo_create'))
        self.assertEqual(response.status_code, 200)

    def test_todo_create_post(self):
        """Test creating a todo via POST"""
        response = self.client.post(reverse('todo:todo_create'), {
            'title': 'New Todo',
            'description': 'New Description'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after creation
        self.assertTrue(Todo.objects.filter(title='New Todo').exists())

    def test_todo_update_view(self):
        """Test todo update view"""
        response = self.client.get(reverse('todo:todo_update', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)

    def test_todo_delete_view(self):
        """Test todo delete view"""
        response = self.client.get(reverse('todo:todo_delete', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
