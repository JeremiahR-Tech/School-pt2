#!/usr/bin/env python
# coding: utf-8

# In[32]:


from PIL import Image


# In[33]:


MAX_COLOR_VALUE = 256
MAX_BIT_VALUE = 8


# In[43]:


def make_image(data, resolution):
    image = Image.new("RGB",resolution)
    image.putdata(data)
    return image

def remove_n_least_significant_bits(value,n):
    value = value >> n
    return value << n

def encode(hide_img, cover_image, n_bits):
    width, height = hide_img.size
    hide_image = hide_img.load()
    cover_image = cover_image.load()
    data = []

    for y in range(height):
        for x in range(width):
            r_hide, g_hide, b_hide = hide_image[x,y]
            r_hide = r_hide >> MAX_BIT_VALUE - n_bits
            g_hide = g_hide >> MAX_BIT_VALUE - n_bits
            b_hide = b_hide >> MAX_BIT_VALUE - n_bits

            # Removing the least significant bits
            r_cover, g_cover, b_cover = cover_image[x,y]
            r_cover = remove_n_least_significant_bits(r_cover,n_bits)
            g_cover = remove_n_least_significant_bits(g_cover,n_bits)
            b_cover = remove_n_least_significant_bits(b_cover,n_bits)

            data.append( (r_hide + r_cover, g_hide + g_cover, b_hide + b_cover) )

    return make_image(data, hide_img.size)


# In[44]:


def main():
    cov_img = "./lion.jpg"
    hid_img = "./sheep.jpg"
    encoded_img = "./encoded.jpg"
    n_bits = 2

    hid_img = Image.open(hid_img)
    cov_img = Image.open(cov_img)
    
    hid_img = hid_img.resize(cov_img.size)

    encode(hid_img, cov_img,n_bits).save(encoded_img)  


# In[ ]:





# In[45]:


if __name__ == '__main__':
    main()


# In[ ]:




