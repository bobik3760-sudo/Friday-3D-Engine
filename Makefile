include $(DEVKITARM)/3ds_rules
ARCH := -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft
CFLAGS := -g -Wall -O2 -mword-relocations -ffunction-sections $(ARCH) -D__3DS__ -I$(CTRULIB)/include
LDFLAGS := -specs=3dsx.specs -g $(ARCH)

psych3ds.3dsx: psych3ds.elf
psych3ds.elf: source/main.c
	$(CC) $(CFLAGS) $(LDFLAGS) $< -L$(CTRULIB)/lib -lcitro2d -lcitro3d -lctru -lm -o $@
