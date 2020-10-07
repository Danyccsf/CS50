using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;										//* Reference added 

public class GrabPickups : MonoBehaviour {

	private AudioSource pickupSoundSource;

	public static int level = 0;							//* static variable for the level, initialize in 0	
	public Text text;										//* public variable for level indication 

	void Awake() 
	{
		pickupSoundSource = DontDestroy.instance.GetComponents<AudioSource>()[1];
		text.text = "Level : " + level.ToString();			//* It display a text using the variable text
	}

	private void Update()
	{
		if(transform.position.y < -2)						//* If the player falls out of the hole
		{
			SceneManager.LoadScene("GameOver");				//* He looses the game and go to the Screen Game Over
			level = 0;										//* Reset the level
			Destroy(GameObject.Find("WhisperSource"));		//* Destroy the play state sound
		}
	}

	void OnControllerColliderHit(ControllerColliderHit hit) 
	{
		if (hit.gameObject.tag == "Pickup") 
		{
			pickupSoundSource.Play();
			level++;										//* This increases the level in 1 after getting the Pickup
			SceneManager.LoadScene("Play");
		}
	}
}
