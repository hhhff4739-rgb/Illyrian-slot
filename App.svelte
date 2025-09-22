<script>
  let reels = [["", "", ""], ["", "", ""], ["", "", ""]];
  let win = 0;
  let freeSpins = 0;

  const symbolIcons = {
    "Illyrian Coin": "🪙",
    "Helmet": "🪖",
    "Shield": "🛡️",
    "Sword": "⚔️",
    "Amphora": "🏺",
    "Tribal Mask": "🎭",
    "Crown": "👑"
  };

  async function spin() {
    const response = await fetch("/play", { 
      method: "POST", 
      body: JSON.stringify({ free_spins_active: freeSpins }) 
    });
    const data = await response.json();

    reels = data.reels;
    win = data.win;

    if (data.free_spins_won > 0) freeSpins += data.free_spins_won;
    if (freeSpins > 0) freeSpins--;

    if (win > 0) {
      await fetch("/end-round", { method: "POST", body: JSON.stringify({ round_id: data.round_id }) });
    }
  }
</script>

<style>
  .slot-machine { display: inline-block; margin: 20px; }
  .row { display: flex; justify-content: center; margin-bottom: 5px; }
  .symbol {
    font-size: 2rem; margin: 0 10px; padding: 5px; border-radius: 5px;
    transition: transform 0.3s, box-shadow 0.3s;
  }
  .free-spin {
    box-shadow: 0 0 20px 5px gold;
    transform: scale(1.2);
    animation: pulse 1s infinite alternate;
  }
  @keyframes pulse {
    0% { box-shadow: 0 0 10px 2px gold; transform: scale(1.1); }
    100% { box-shadow: 0 0 25px 8px gold; transform: scale(1.2); }
  }
  button { font-size: 1.2rem; padding: 10px 20px; cursor: pointer; background: #8b4513; color: white; border: none; border-radius: 5px; }
</style>

<div class="slot-machine">
  {#each reels as row}
    <div class="row">
      {#each row as symbol}
        <span class="symbol {freeSpins > 0 ? 'free-spin' : ''}">{symbolIcons[symbol]}</span>
      {/each}
    </div>
  {/each}
</div>

<p>Win: {win}</p>
<p>Free Spins: {freeSpins}</p>
<button on:click={spin} disabled={freeSpins === 0 && win === 0}>
  {freeSpins > 0 ? 'Free Spin!' : 'Spin'}
</button>
