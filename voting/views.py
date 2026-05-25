from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Candidate
from .blockchain import blockchain


# ---------------------------
# LOGIN
# ---------------------------
def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            request.session['otp'] = "123456"
            request.session['otp_verified'] = False
            request.session['face_verified'] = False
            request.session['voted'] = False

            return redirect('verify_otp')
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


# ---------------------------
# OTP VERIFY
# ---------------------------
def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        session_otp = request.session.get("otp")

        if entered_otp == session_otp:
            request.session['otp_verified'] = True
            return redirect("face_auth")
        else:
            return render(request, "verify_otp.html", {"error": "Invalid OTP"})

    return render(request, "verify_otp.html")


# ---------------------------
# FACE AUTH
# ---------------------------
def face_auth(request):
    if request.method == "POST":
        otp = request.POST.get("otp")

        if otp == "1234":
            request.session['face_verified'] = True
            return redirect("vote")
        else:
            return render(request, "face_auth.html", {"error": "Invalid OTP"})

    return render(request, "face_auth.html")


# ---------------------------
# VOTE
# ---------------------------
@login_required
def vote(request):

    candidates = Candidate.objects.all()

    if request.method == "POST":

        # Prevent second vote
        if request.session.get('voted'):
            return redirect('results')

        candidate_id = request.POST.get("candidate")

        if candidate_id:
            candidate = get_object_or_404(Candidate, id=candidate_id)
            candidate.votes += 1
            candidate.save()

            # Store in blockchain
            vote_data = {
                "voter": request.user.username,
                "candidate": candidate.name
            }
            blockchain.add_block(vote_data)

            request.session['voted'] = True
            return redirect("results")

    return render(request, "vote.html", {"candidates": candidates})


# ---------------------------
# RESULTS
# ---------------------------
@login_required
def results(request):
    candidates = Candidate.objects.all()
    return render(request, "results.html", {"candidates": candidates})


# ---------------------------
# BLOCKCHAIN STATUS
# ---------------------------
@login_required
def blockchain_status(request):
    return render(request, "blockchain_status.html", {
        "is_valid": blockchain.is_chain_valid(),
        "total_blocks": len(blockchain.chain),
        "chain": blockchain.chain
    })


# ---------------------------
# LOGOUT
# ---------------------------
def user_logout(request):
    logout(request)
    return redirect('login')