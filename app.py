import streamlit as st
import sqlite3
import grize_core as engine
import matplotlib.pyplot as plt
import networkx as nx

st.set_page_config(page_title="Grize PCC V5", layout="wide")
st.title("Grize PCC V5 - Web")
st.write("Ca marche! Si tu vois ce texte, l'écran blanc est fini.")

notion = st.sidebar.text_input("Notion", "pavé")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Construire")
    src = st.text_input("Source", notion)
    cible = st.text_input("Cible", "plage")
    op = st.selectbox("Op", ["γ1","ρ3","θ5","R","θ3"])
    imP = st.text_input("im(P)")
    if st.button("Ajouter"):
        engine.log(notion, op, src, cible, imP)
        st.success(f"Ajouté {src} -> {cible}")
        st.rerun()

with col2:
    con=sqlite3.connect(engine.DB); cur=con.cursor()
    cur.execute("SELECT id FROM notions WHERE nom=?",(notion,))
    r=cur.fetchone()
    if r:
        cur.execute("SELECT op_code, src, cible FROM operations WHERE notion_id=?", (r[0],))
        rows=cur.fetchall()
        st.table(rows)
        if rows and st.button("Graphe"):
            G=nx.DiGraph()
            for o,s,c in rows: G.add_edge(s,c,label=o)
            pos=nx.spring_layout(G)
            fig, ax = plt.subplots()
            nx.draw(G,pos,with_labels=True,node_color="lightyellow",node_size=2000, ax=ax)
            st.pyplot(fig)
    con.close()
