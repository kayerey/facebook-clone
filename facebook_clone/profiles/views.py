from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .models import Comment, Post, Profile


def profile_page(request):
    profile = Profile.objects.first()
    error = ''

    if request.method == 'POST' and profile:
        picture = request.FILES.get('profile_picture')

        if picture is None:
            error = 'Please choose a picture first.'
        elif not picture.content_type.startswith('image/'):
            error = 'Please upload an image file.'
        else:
            profile.profile_picture = picture
            profile.save()
            return redirect('profile')

    posts = []
    if profile:
        posts = Post.objects.filter(profile=profile).order_by('-created_at')

    return render(request, 'profiles/profile.html', {
        'profile': profile,
        'error': error,
        'posts': posts,
        'liked_posts': request.session.get('liked_posts', []),
    })


def create_post(request):
    profile = Profile.objects.first()

    if request.method == 'POST' and profile:
        text = request.POST.get('text', '').strip()
        image = request.FILES.get('image')

        # Ignore the file if it is not an image
        if image and not image.content_type.startswith('image/'):
            image = None

        # Only save if there is something to post
        if text or image:
            Post.objects.create(profile=profile, text=text, image=image)

    return redirect('profile')


def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        liked = request.session.get('liked_posts', [])

        if post.id in liked:
            liked.remove(post.id)
            post.likes -= 1
        else:
            liked.append(post.id)
            post.likes += 1

        post.save()
        request.session['liked_posts'] = liked

    return redirect(reverse('profile') + f'#post-{post.id}')


def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        text = request.POST.get('text', '').strip()

        if text:
            Comment.objects.create(post=post, text=text)

    return redirect(reverse('profile') + f'#post-{post.id}')