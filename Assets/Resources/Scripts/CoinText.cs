using UnityEngine;
using UnityEngine.UI;
using System.Collections;

[RequireComponent(typeof(Text))]
public class CoinText : MonoBehaviour {

	public GameObject helicopter;
	private Text text;
	private int coins;

	// Use this for initialization
	void Start () {
		text = GetComponent<Text>();
	}

	// Update is called once per frame
	void Update () {
		if (helicopter != null) {

			//* add gems score to the coins score
			coins = helicopter.GetComponent<HeliController>().coinTotal + helicopter.GetComponent<HeliController>().gemTotal;	
		}
		text.text = "Coins: " + coins;
	}
}
