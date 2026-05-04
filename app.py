from flask import Flask, redirect, render_template, request, url_for

from exercises import Game


app = Flask(__name__)
game_instance = Game()
session_active = True


def current_message():
	if not session_active:
		return "Game session ended."
	if game_instance.tie:
		return "Tie game!"
	if game_instance.winner:
		return f"{game_instance.winner} wins the game!"
	return f"It's player {game_instance.turn}'s turn!"


@app.route("/", methods=["GET", "POST"])
def index():
	global session_active

	if request.method == "POST":
		action = request.form.get("action")
		if action == "move" and session_active:
			move = request.form.get("move", "")
			game_instance.make_move(move)
			if game_instance.winner:
				game_instance.update_records()
		if action == "play_again":
			session_active = True
			game_instance.reset_game()
		if action == "quit":
			session_active = False

	return render_template(
		"index.html",
		board=game_instance.board,
		message=current_message(),
		session_active=session_active,
		winner=game_instance.winner,
		tie=game_instance.tie,
		records=game_instance.records,
	)


@app.post("/reset")
def reset():
	global session_active
	session_active = True
	game_instance.reset_game()
	return redirect(url_for("index"))


if __name__ == "__main__":
	app.run(host="127.0.0.1", port=5000, debug=False)
