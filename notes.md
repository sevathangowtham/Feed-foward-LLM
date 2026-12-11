## understand the feed forward networking(FFN)

Feed FOrward newtwork is a neural network inside the transformer that process the information that recive from the attention. keep in you mind both will do different job. 

own word to understand:
```let's understand we have one bucket inside the bucket  we have cupple of things one will  understand how the mening of each word not just dictnary to hold a meaning it will change based on thire surrending word. the aother one process the information that resive from the attention.```

## both will do different job.

```Attention``` : help each token to understand the relation with other token.

```Feed Forward``` : process the information and learn usefull patter and feature from it.

## why do we need feed forward when we have attention .
lets understand we have ```i was siting near to the rever bank``` so here we know that attention will look at the other word the ```bank``` never come financial side so the attention can understand the process well.

## feed forward network.

the attention gathered contextual information but still model need to transform and process that information.

this were FFN will come into picture learn the usefull patter and feture from it. 

Input token

```bank -> sellf-attention  -> feed-forward -> update token```

## math's need to do .