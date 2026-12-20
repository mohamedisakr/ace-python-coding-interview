# Goodreads **Top Shelves** are the raw, unfiltered custom tags applied by individual readers
from collections import Counter
from re import findall

text = """Places Made of Information  
As we’ve said before, the experience of using digital products and services is  
expanding to encompass multiple devices in different places and times. It’s  
important to recognize that we interact with these products and services through  
the use of language: labels, menus, descriptions, visual elements, content, and  
their relationships with one another create an environment that differentiates  
these experiences and facilitates understanding (or not!). For example, the  
language employed by a recipe app on a mobile phone is bound to be different  
from that employed by an auto insurance company’s website. These differences  
in language help define them as distinct “places” that people can visit to  
accomplish certain specific tasks: they create a frame for the information they  
convey, allowing us to understand it relative to concepts we already know.  
In his book Understanding Context, information architect Andrew Hinton argues  
that we make sense of these experiences much like we do physical places: by  
picking up on particular words and images that define what can and can’t be  
done in the environment—be it an idyllic open field in the English countryside  
or a web search engine. Digital experiences are new (and very real) types of  
places made of information; the design challenge lies in making them be  
coherent across multiple contexts. As Andrew says, “Information architecture is  
a discipline well-suited for attending to these challenges. It has been working  
with them in one way or another for decades."
"""

# Extract words (including apostrophes/contractions) and normalize case
words = findall(r"[a-z]+(?:'[a-z]+)?", text.lower())

stopwords = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "can't",
    "for", "from", "in", "is", "it", "it's", "of", "on", "or", "that",
    "the", "their", "them", "these", "to", "we", "we've", "with"
}

content_words = Counter(w for w in words if w not in stopwords)

print("Total word tokens:", len(words))
print("Top content words:", content_words.most_common(10))
