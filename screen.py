"""Pantalla compartida. No registra jugadores ni controla la partida."""
import json
import os
from base64 import b64encode
from functools import lru_cache
from io import BytesIO
from urllib.parse import urljoin, urlsplit

import qrcode
import streamlit as st
from utils import database as db
from player import _render_countdown, _render_vote_bars
from utils.scoring import get_game2_vote_summary


@lru_cache(maxsize=8)
def qr_png(url):
    buf = BytesIO()
    qrcode.make(url, box_size=8, border=4).save(buf, format="PNG")
    return b64encode(buf.getvalue()).decode("ascii")


def join_codes():
    base = os.getenv("MINIGAMES_URL") or st.context.url
    if not base or urlsplit(base).hostname in (None, "localhost", "127.0.0.1", "::1", "0.0.0.0"):
        st.warning("Abre la pantalla desde la dirección de red del ordenador.")
        return
    cards = []
    for view, title, action in (
        ("play", "🎮 Jugadores", "Unirse a la partida"),
        ("admin", "🔧 Editor", "Administrar la partida"),
    ):
        code = qr_png(urljoin(base, "?view=" + view))
        cards.append(f"""
            <div style="flex:1;min-width:0;text-align:center;background:#ffffff0d;
                        border:1px solid #ffffff40;border-radius:20px;padding:16px 6px">
              <h2 style="padding:0 0 12px">{title}</h2>
              <img alt="QR para {action.lower()}" style="width:min(100%, 32vh, 296px);
                   border-radius:10px;image-rendering:pixelated"
                   src="data:image/png;base64,{code}">
              <div style="margin-top:10px;font-size:1.2rem;color:white">{action}</div>
            </div>""")
    st.markdown('<div style="display:flex;gap:20px">' + "".join(cards) + "</div>",
                unsafe_allow_html=True)


def ranking(rows, key):
    for pos, row in enumerate(rows, 1):
        st.subheader(f"{pos}. {row['avatar']} {row['name']}  ·  {row[key]} pts")


@st.fragment(run_every=1)
def render_screen():
    game = db.get_current_game()
    players = db.get_all_players()
    total = len(players)
    if not game:
        games = db.get_all_games()
        if any(g["status"] == "finished" for g in games):
            final = all(g["status"] == "finished" for g in games)
            st.title("🏆 Clasificación final" if final else "🏆 Clasificación general")
            ranking(db.get_leaderboard(), "total_score")
        else:
            st.title("🎮 Las Vascongadas")
            join_codes()
            st.subheader(f"{total} jugadores · El administrador iniciará la partida")
            for p in players:
                st.subheader(f"{p['avatar']} {p['name']}")
        return
    if game["show_leaderboard"]:
        st.title("🏆 Clasificación general")
        ranking(db.get_leaderboard(), "total_score")
        return
    gid = game["game_id"]
    rnd = db.get_active_round_for_player(gid)
    if not rnd:
        st.title(game["title"])
        st.header("Preparando la siguiente ronda…")
        return
    rid = rnd["round_id"]
    phase = rnd["status"]
    st.subheader(f"{game['title']}  ·  Ronda {rnd['round_number']}")
    if phase in ("announcing", "betting"):
        st.title(rnd["topic"])
        if phase == "betting":
            st.header(f"🎲 Apuestas recibidas · {db.count_bets_submitted(rid)}/{total}")
        else:
            st.header("Prepara tu apuesta")
        return
    st.title(rnd["question"])
    if phase == "active":
        _render_countdown(rnd.get("started_at"), gid)
        cols = st.columns(2)
        for i, option in enumerate(rnd["options"] or []):
            with cols[i % 2].container(border=True):
                st.header(option)
        st.subheader(f"Respuestas recibidas · {db.count_answers_submitted(rid)}/{total}")
        return
    answer = rnd["correct_answer"]
    if gid == 2:
        _render_vote_bars(get_game2_vote_summary(rid), winner=answer)
    elif answer:
        if gid == 1:
            answer = " → ".join(json.loads(answer))
        st.header(f"✅ {answer}")
    st.subheader("Puntos de la ronda")
    ranking(db.get_round_scores(rid), "final_score")
