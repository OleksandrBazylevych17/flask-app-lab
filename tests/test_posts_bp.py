import unittest
from app import create_app, db
from app.posts.models import Post


class PostTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app('test')
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
    
    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_create_post(self):
        with self.app.app_context():
            response = self.client.post('/posts/create', data={
                'title': 'My first post',
                'content': 'This is the content of my first post',
                'category': 'publication',
                'publish_date': '2025-12-06T12:00',
                'is_active': True
            }, follow_redirects=True)
            
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Post added successfully', response.data)
            
            post = db.session.query(Post).filter_by(title='My first post').first()
            self.assertIsNotNone(post)
            self.assertEqual(post.content, 'This is the content of my first post')
    
    def test_list_posts(self):
        with self.app.app_context():
            post1 = Post(title='Post 1', content='Content 1', category='news', is_active=True)
            post2 = Post(title='Post 2', content='Content 2', category='tech', is_active=True)
            
            db.session.add_all([post1, post2])
            db.session.commit()
            
            response = self.client.get('/posts/list')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Post 1', response.data)
            self.assertIn(b'Post 2', response.data)
    
    def test_view_post(self):
        with self.app.app_context():
            post = Post(title='Test Post', content='This is a test post content', category='tech', is_active=True)
            db.session.add(post)
            db.session.commit()
            
            response = self.client.get(f'/posts/{post.id}')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Test Post', response.data)
            self.assertIn(b'This is a test post content', response.data)
    
    def test_update_post(self):
        with self.app.app_context():
            post = Post(title='Original Title', content='Original content', category='news', is_active=True)
            db.session.add(post)
            db.session.commit()
            
            response = self.client.post(f'/posts/{post.id}/update', data={
                'title': 'Updated Title',
                'content': 'Updated content for the post',
                'category': 'tech',
                'publish_date': '2025-12-06T14:00',
                'is_active': True
            }, follow_redirects=True)
            
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Post updated successfully', response.data)
            
            updated_post = db.session.get(Post, post.id)
            self.assertEqual(updated_post.title, 'Updated Title')
    
    def test_delete_post_confirmation(self):
        with self.app.app_context():
            post = Post(title='To Delete', content='This post will be deleted', category='other', is_active=True)
            db.session.add(post)
            db.session.commit()
            post_id = post.id
            
            response = self.client.get(f'/posts/{post_id}/delete')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Are you sure you want to delete this post?', response.data)
            self.assertIn(b'To Delete', response.data)
            
            post_still_exists = db.session.get(Post, post_id)
            self.assertIsNotNone(post_still_exists)
    
    def test_delete_post(self):
        with self.app.app_context():
            post = Post(title='To Delete', content='This post will be deleted', category='other', is_active=True)
            db.session.add(post)
            db.session.commit()
            post_id = post.id
            
            response = self.client.post(f'/posts/{post_id}/delete', follow_redirects=True)
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Post deleted successfully', response.data)
            
            deleted_post = db.session.get(Post, post_id)
            self.assertIsNone(deleted_post)


if __name__ == '__main__':
    unittest.main()
