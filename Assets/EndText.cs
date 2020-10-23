using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.SceneManagement;

public class EndText : MonoBehaviour
{
    public GameObject BoxCollider;
    private Text text;

    // Start is called before the first frame update
    void Start()
    {
        text = GetComponent<Text>();

        // start text off as completely transparent black
		text.color = new Color(0, 0, 0, 0);
    }

    // Update is called once per frame
    void Update()
    {
        if (BoxCollider.GetComponent<EndGame>().hit == true) 
        {
            // reveal text only when collision is produced
			text.color = new Color(1, 0, 0, 1);
            
            text.text = "You Won! Press Enter to Return";

            // press enter to return
			if (Input.GetButtonDown("Submit")) {

				// reload entire scene
				SceneManager.LoadScene("Level");
			}
		}
    }
}