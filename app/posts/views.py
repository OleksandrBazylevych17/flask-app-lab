from flask import render_template, redirect, url_for, flash, request
from . import posts_bp
from .models import Post
from .forms import PostForm
from app import db


@posts_bp.route('/list')
def list_posts():
    page = request.args.get('page', 1, type=int)
    posts = Post.query.filter_by(is_active=True).order_by(Post.posted.desc()).paginate(page=page, per_page=10)
    return render_template('posts/posts.html', posts=posts)


@posts_bp.route('/create', methods=['GET', 'POST'])
def create():
    form = PostForm()
    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            category=form.category.data,
            posted=form.publish_date.data,
            is_active=form.is_active.data,
            author='Current User'
        )
        db.session.add(post)
        db.session.commit()
        flash('Post added successfully', 'success')
        return redirect(url_for('posts.view_post', post_id=post.id))
    
    return render_template('posts/add_post.html', form=form)


@posts_bp.route('/<int:post_id>')
def view_post(post_id):
    post = Post.query.get_or_404(post_id)
    if not post.is_active:
        flash('This post is not available', 'warning')
        return redirect(url_for('posts.list_posts'))
    return render_template('posts/detail_post.html', post=post)


@posts_bp.route('/<int:post_id>/update', methods=['GET', 'POST'])
def update(post_id):
    post = Post.query.get_or_404(post_id)
    form = PostForm()
    
    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        post.category = form.category.data
        post.posted = form.publish_date.data
        post.is_active = form.is_active.data
        db.session.commit()
        flash('Post updated successfully', 'info')
        return redirect(url_for('posts.view_post', post_id=post.id))
    
    elif request.method == 'GET':
        form.title.data = post.title
        form.content.data = post.content
        form.category.data = post.category
        form.publish_date.data = post.posted
        form.is_active.data = post.is_active
    
    return render_template('posts/add_post.html', form=form, post=post)


@posts_bp.route('/<int:post_id>/delete', methods=['GET', 'POST'])
def delete(post_id):
    post = Post.query.get_or_404(post_id)
    
    if request.method == 'POST':
        db.session.delete(post)
        db.session.commit()
        flash('Post deleted successfully', 'danger')
        return redirect(url_for('posts.list_posts'))
    
    return render_template('posts/delete_confirm.html', post=post)
