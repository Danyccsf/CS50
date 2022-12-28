
## Test 1

- 1 convolutional layer: 32 filters with kernel size 3x3
- 1 max pooling layer: pool size 2x2
- 1 dropout layer with 0.5 dropout rate
- 1 hidden layer (128 neurons)

Results: 333/333 - 2s - loss: 0.2517 - accuracy: 0.9388 - 2s/epoch - 5ms/step

## Test 2

- 2 convolutional layer: 32, 64 filter with kernel size 3x3
- 2 max pooling layers: pool size 2x2
- 1 dropout layer with 0.5 dropout rate
- 1 hidden layer (128 neurons)

Results: 333/333 - 2s - loss: 0.1226 - accuracy: 0.9658 - 2s/epoch - 6ms/step

Observations: Test 2 respect Test 1. The accuracy is better and the loss is lower.
The number of convolutional layers is increased and the number of max pooling layers is increased. This combination of parameters works better.

## Test 3

- 1 convolutional layer: 32 filter with kernel size 5x5
- 1 max pooling layers: pool size 5x5
- 1 dropout layer with 0.5 dropout rate
- 1 hidden layer (128 neurons)

Results: 333/333 - 2s - loss: 1.3702 - accuracy: 0.5668 - 2s/epoch - 7ms/step

Observations: Test 3 respect Test 2. The accuracy is worse and the loss is higher.
The kernel size is increased. This combination of parameters works worse.

## Test 4

- 2 convolutional layers: 32, 64 filters with kernel size 3x3
- 2 max pooling layers: pool size 2x2
- 1 dropout layer with 0.2 dropout rate
- 1 hidden layer (128 neurons)

Results: 333/333 - 2s - loss: 0.1858 - accuracy: 0.9634 - 2s/epoch - 6ms/step

Observations: Test 4 respect Test 2. 
The dropout rate is decreased.
The accuracy is slightly worse and the loss is slightly higher.

## Test 5

- 3 convolutional layers: 32, 64, 128 filters with kernel size 3x3
- 3 max pooling layers: pool size 3x3
- 1 dropout layer with 0.4 dropout rate
- 3 hidden layer (128 neurons)

Results: 333/333 - 2s - loss: 0.0870 - accuracy: 0.9781 - 2s/epoch - 6ms/step

Observations: Test 5 respect the previous tests. The accuracy is better and the loss is lower.
The number of convolutional layers is increased and the number of max pooling layers is increased. The number of hidden layers is increased. The dropout rate is increased. 
This combination of parameters works better.

