using System;
using System.Collections.Generic;
using UnityEngine;
//using UnityEngine.SceneManagement;

public class EndGame : MonoBehaviour
{
    public Boolean hit = false;                         //* initially there is no end collision

    // Start is called before the first frame update
    void Start()
    {
        
    }

    // Update is called once per frame
    void Update()
    {
        
    }

    void OnTriggerEnter(Collider other)                 //* flag hit is with end collision
    {
        hit = true;
    }
}
