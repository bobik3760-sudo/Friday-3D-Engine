include $(DEVKITARM)/3ds_rules
CFLAGS := -O2 -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft -D__3DS__ -I$(CTRULIB)/include
LDFLAGS := -specs=3dsx.specs -march=armv6k -mfloat-abi=hard -mtp=soft
psych3ds.3dsx: psych3ds.elf
psych3ds.elf: source/main.c
	$(CC) $(CFLAGS) $(LDFLAGS) $< -L$(CTRULIB)/lib -lcitro2d -lcitro3d -lctru -lm -o $@
