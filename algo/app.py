from flask import Flask, render_template, redirect, url_for, flash
from algosdk import account, mnemonic
from algosdk.v2client import algod

app = Flask(__name__)
app.secret_key = "supersecret"  # Required for flash messages

# Algorand Testnet Node
ALGOD_ADDRESS = "https://testnet-api.algonode.cloud"
ALGOD_TOKEN = ""
algod_client = algod.AlgodClient(ALGOD_TOKEN, ALGOD_ADDRESS)

# Global variables
private_key = None
address = None


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/create_account")
def create_account():
    global private_key, address
    private_key, address = account.generate_account()
    phrase = mnemonic.from_private_key(private_key)
    flash(f"✅ Account created!\nAddress: {address}\nMnemonic: {phrase}", "success")
    return redirect(url_for("index"))


@app.route("/copy_address")
def copy_address():
    global address
    if address:
        flash(f"📋 Address copied: {address}", "info")
    else:
        flash("⚠️ No account available. Please create one first.", "error")
    return redirect(url_for("index"))


@app.route("/copy_mnemonic")
def copy_mnemonic():
    global private_key
    if private_key:
        phrase = mnemonic.from_private_key(private_key)
        flash(f"🔐 Mnemonic copied: {phrase}", "info")
    else:
        flash("⚠️ No account available. Please create one first.", "error")
    return redirect(url_for("index"))


@app.route("/faucet")
def faucet():
    flash("💧 Use Algo TestNet Dispenser: https://bank.testnet.algorand.network/", "info")
    return redirect(url_for("index"))


@app.route("/balance")
def balance():
    global address
    if not address:
        flash("⚠️ Please create an account first.", "error")
        return redirect(url_for("index"))

    try:
        account_info = algod_client.account_info(address)
        amount = account_info.get("amount", 0) / 1e6
        flash(f"💰 Balance: {amount} Algos", "success")
    except Exception as e:
        flash(f"❌ Error fetching balance: {e}", "error")
    return redirect(url_for("index"))


@app.route("/create_asa")
def create_asa():
    flash("🪙 ASA creation function coming soon...", "info")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
